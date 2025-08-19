import h5py
import numpy as np
import matplotlib.pyplot as plt

file_path = r"C:\msys64\home\Canberk\results\2025-04-14\14_1\000001108-sample.h5"

channel_data = []

with h5py.File(file_path, 'r') as f:
    datasets_group = f['datasets']
    
    sample_period = np.array(datasets_group['sampler_sampleperiod'])
    print("Sample period:", sample_period)

    for ch in range(8):
        key = f'sampler_ch_{ch}'
        data = np.array(datasets_group[key])
        channel_data.append(data)
        print(f"Channel {ch} data shape: {data.shape}")
        
for ch, data in enumerate(channel_data):

    sample_index = np.arange(len(data))
    
    plt.figure()
    plt.plot(sample_index, data, label=f'Channel {ch}')
    plt.xlabel('Sample Index')
    plt.ylabel('Signal Value')
    plt.title(f'Recorded Signal – Channel {ch}')
    plt.legend()
    plt.grid(True)
    plt.show()
