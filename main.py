import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sensor = pd.DataFrame({
    'device': ['D1', 'D2', 'D1', 'D3', 'D2', 'D1', 'D3', 'D2', 'D3', 'D1', 'D2', 'D3', 'D1'],
    'ts': ['2026-11-01 08:00', '2026-11-01 08:00', '2026-11-01 09:00', '2026-11-01 08:00',
           '2026-11-01 09:00', '2026-11-01 10:00', '2026-11-01 09:00', '2026-11-01 10:00',
           '2026-11-01 10:00', '2026-11-01 11:00', '2026-11-01 11:00', '2026-11-01 11:00',
           '2026-11-01 08:00'],
    'temp': [22.5, 24.0, np.nan, 30.5, 24.5, 23.5, 31.0, 999.0, 32.0, 24.0, np.nan, 29.5, 22.5],
    'humidity': [45, 50, 47, 60, np.nan, 46, 62, 52, 65, 48, 53, 58, 45],
    'zone': [' north', 'South', 'North ', 'EAST', 'south', 'north', 'east', 'SOUTH',
             'East', 'North', 'south', 'east', ' north']
})

# B6: remove duplicates and clean zone
sensor = sensor.drop_duplicates()
sensor['zone'] = sensor['zone'].str.strip().str.title()

# B7: faulty readings to NaN, fill with device mean
sensor.loc[sensor['temp'] > 100, 'temp'] = np.nan
sensor['temp'] = sensor['temp'].fillna(sensor.groupby('device')['temp'].transform('mean'))
sensor['ts'] = pd.to_datetime(sensor['ts'])
sensor = sensor.sort_values('ts')


fig, axes = plt.subplots(1, 2, figsize=(12, 4))

sns.lineplot(data=sensor, x='ts', y='temp', hue='device', marker='o', ax=axes[0])
axes[0].set_title('Temperature over Time by Device')

sns.boxplot(data=sensor, x='zone', y='humidity', ax=axes[1])
axes[1].set_title('Humidity by Zone')

plt.tight_layout()
plt.show()