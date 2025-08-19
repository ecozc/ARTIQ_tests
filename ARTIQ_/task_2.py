from artiq.experiment import *

class LEDSequenceThreePins(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.ttls = [self.get_device(f"ttl{i}") for i in range(3)]

    @kernel
    def run(self):
        self.core.reset()
        delay(1*ms)

        sequence_order = [0, 1, 2]   
        on_duration = 1*ms          
        delay_between = 0.1*ms        
        repeat = 10000               
        
        for _ in range(repeat):
            for channel in sequence_order:
                self.ttls[channel].pulse(on_duration)
                at_mu(now_mu() - self.core.seconds_to_mu(on_duration + 2*ns))
                
