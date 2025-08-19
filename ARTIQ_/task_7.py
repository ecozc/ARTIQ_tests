from artiq.experiment import *

class TwoPhaseSignalExperiment(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.setattr_device("urukul0_cpld")
        self.setattr_device("urukul0_ch0")
        self.setattr_device("urukul0_ch1")

        self.setattr_argument("frequency_MHz", NumberValue(10.0, min=0.1, max=50.0,
                                                           scale=1.0, unit="MHz"))
        self.setattr_argument("att_dB", NumberValue(10.0, min=0.0, max=31.5,
                                                    scale=0.1, unit="dB"))

    @kernel
    def run(self):
        self.core.reset()

        self.urukul0_cpld.init()
        self.urukul0_ch0.init()
        self.urukul0_ch1.init()
        delay(1 * ms)

        frequency = self.frequency_MHz * 1e6

        self.urukul0_ch0.set_phase_mode(1)
        self.urukul0_ch1.set_phase_mode(1)


        self.urukul0_ch0.set_att(self.att_dB)
        self.urukul0_ch1.set_att(self.att_dB)

        start_mu = now_mu() + self.core.seconds_to_mu(10*ms)
        self.urukul0_ch0.set(frequency, phase=0.0)
        at_mu(start_mu)
        self.urukul0_ch1.set(frequency, phase=0.5)

        self.urukul0_ch0.sw.on()
        self.urukul0_ch1.sw.on()

        while True:
            delay(1 * s)
