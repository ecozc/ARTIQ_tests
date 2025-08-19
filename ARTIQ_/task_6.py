from artiq.experiment import *
import numpy as np
from artiq.coredevice.sampler import adc_mu_to_volt


class sample(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.sampler0 = self.get_device("sampler0")

    
    def prepare(self):
        samplingRate = 10000*Hz
        samplingDuration = 0.2*s
        self.numberOfSamples = int(samplingRate * samplingDuration)
        self.samplingPeriod = 1 / samplingRate
        self.data = np.full((self.numberOfSamples,8),0,dtype=np.int32)

    @kernel
    def run(self):
        self.core.reset()
        self.core.break_realtime()

        self.sampler0.init()
        delay(1*ms)
        self.sampler0.set_gain_mu(0, 0)
        self.sampler0.set_gain_mu(1, 0)
        delay(1*ms)

        sampleStart = now_mu() + self.core.seconds_to_mu(1*ms)
        for i in range(self.numberOfSamples):
            at_mu(sampleStart + self.core.seconds_to_mu(i*self.samplingPeriod))
            self.sampler0.sample_mu(self.data[i])


    def analyze(self):
        for i in range(8):
            channel = i + 8 - len(self.data[i])
            gain = (self.sampler0.gains >> (channel*2)) & 0b11
            self.set_dataset("sampler_ch_" + str(i), adc_mu_to_volt(self.data[:,i], gain, self.sampler0.corrected_fs))
        
        self.set_dataset("sampler_sampleperiod", self.samplingPeriod)