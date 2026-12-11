import numpy as np
import pandas as pd

sensor = pd.DataFrame({
'device': ['D1','D2','D1','D3','D2','D1','D3','D2','D3','D1','D2','D3','D1'],
'ts': ['2026-11-01 08:00','2026-11-01 08:00','2026-11-01 09:00','2026-11-01 08:00','2026-11-01 09:00',
       '2026-11-01 10:00','2026-11-01 09:00','2026-11-01 10:00','2026-11-01 10:00','2026-11-01 11:00',
       '2026-11-01 11:00','2026-11-01 11:00','2026-11-01 08:00'],
'temp': [22.5,24.0,np.nan,30.5,24.5,23.5,31.0,999.0,32.0,24.0,np.nan,29.5,22.5],
'humidity': [45,50,47,60,np.nan,46,62,52,65,48,53,58,45],
'zone': [' north','South','North ','EAST','south','north','east','SOUTH','East','North','south','east',' north']
})

# (a) and (b)
df = sensor.drop_duplicates().copy()
df['zone'] = df['zone'].str.strip().str.title()
df['ts'] = pd.to_datetime(df['ts'])
df['hour'] = df['ts'].dt.hour
df.loc[df['temp'] > 100, 'temp'] = np.nan
df['temp'] = df['temp'].fillna(df.groupby('device')['temp'].transform('mean'))
df['humidity'] = df['humidity'].fillna(df.groupby('zone')['humidity'].transform('median'))
print(df)
print("\nSouth median humidity:", df.loc[df['zone'] == 'South', 'humidity'].median())

# (c)
pivot = df.pivot_table(index='hour', columns='device', values='temp', aggfunc='mean').round(2)
print("\n", pivot)

# (d)
summary = df.groupby('device').agg(readings=('temp','size'), avg_temp=('temp','mean'),
max_temp=('temp','max'), avg_humidity=('humidity','mean')).round(2)
print("\n", summary)

# (e)
df['hot'] = df['temp'] > df.groupby('zone')['temp'].transform('mean')
print("\nHot readings:", df['hot'].sum())