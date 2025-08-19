from artiq.experiment import *

class LEDSequenceThreePins_3(EnvExperiment):
    def build(self):
        self.setattr_device("core")
        self.ttls = [self.get_device(f"ttl{i}") for i in range(3)]

    @kernel
    def run(self):
        self.core.reset()
        delay(1*ms)
        
        sequence_order = [0, 1, 2]    
        on_duration = 1000*ms         
        delay_between = 100*ms        
        repeat = 3                  
        
        for i in range(repeat):
            for channel in sequence_order:
                self.ttls[channel].pulse(on_duration)
                delay(delay_between)
            
            print("Repeat", i + 1, now_mu())
            
        print("Sequence complete.")




        current_time = now_mu() - self.core.seconds_to_mu(10000*ms)
        at_mu(current_time)
        self.ttls[0].pulse(100*ms)
