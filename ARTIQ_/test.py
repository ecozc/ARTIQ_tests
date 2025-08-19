from artiq.experiment import *

class FrequencyRamp(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("urukul0_cpld")

        self.setattr_device("urukul0_ch2")
        
       
        self.setattr_argument("start_frequency_MHz", NumberValue(1.0, min=0.1, max=100.0,
                                                                 scale=0.1, unit="MHz"))
        self.setattr_argument("end_frequency_MHz", NumberValue(10.0, min=0.1, max=100.0,
                                                               scale=0.1, unit="MHz"))
        self.setattr_argument("ramp_duration_ms", NumberValue(1000.0, min=1.0, max=10000.0,
                                                                scale=1.0, unit="ms"))
        self.setattr_argument("att_dB", NumberValue(10.0, min=0.0, max=31.5,
                                                    scale=0.1, unit="dB"))

    @kernel
    def run(self):
        self.core.reset()
        self.urukul0_cpld.init()
        self.urukul0_ch2.init()
        delay(1 * ms)
        

        start_freq = self.start_frequency_MHz * 1e6   # in Hz
        end_freq = self.end_frequency_MHz * 1e6
        ramp_duration = self.ramp_duration_ms * ms    # in machine units
        
        
        self.urukul0_ch2.set_att(self.att_dB)
        
        steps = 1000  
        step_delay = ramp_duration / steps
        freq_step = (end_freq - start_freq) / steps
        
        current_freq = start_freq
        self.urukul0_ch2.set(current_freq, phase=0.0)
        self.urukul0_ch2.sw.on()
        
        # Loop to update the frequency linearly.
        for i in range(steps):
            current_freq += freq_step
            self.urukul0_ch2.set(current_freq, phase=0.0)
            delay(step_delay)
        
        # Once the ramp is complete, hold the final frequency.
        while True:
            delay(1 * s)
