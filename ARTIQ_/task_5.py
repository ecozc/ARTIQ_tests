from artiq.experiment import *

class ZotinoFastinoSequence(EnvExperiment):
    def build(self):
        # Core device is required for RTIO scheduling.
        self.setattr_device("core")
        # Initialize the Zotino (analog/dac) and Fastino (digital) devices.
        self.setattr_device("fastino0")
        
    
    @kernel
    def run(self):
        self.core.reset()
        delay(1*ms)
        

        repeat = 10
        delay_time = 100*ms

        # Loop through a number of iterations.
        for i in range(repeat):
            # Compute an analog voltage value for the Zotino.
            # Here we simply increase the voltage (or DAC value) by 0.1 each iteration.
            voltage = 0.1 * i  # Voltage in Volts (or your DAC's units)
            # Use set_dac() from the Zotino API.
            self.fastino0.set_dac(0, voltage)
            delay(delay_time)
            
        print("Sequence complete.")
