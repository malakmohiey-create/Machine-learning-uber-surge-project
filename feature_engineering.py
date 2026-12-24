import numpy as np
import pandas as pd


def add_time_features(df, ts_col='time_stamp', unit='ms', tz='America/New_York'):
    df = df.copy()
    utc = pd.to_datetime(df[ts_col], unit=unit, utc=True)
    local = utc.dt.tz_convert(tz)

    df['datetime_utc'] = utc.dt.tz_localize(None).astype('datetime64[ns]')  # used for the weather join
    df['hour'] = local.dt.hour
    df['day'] = local.dt.day
    df['day_of_week'] = local.dt.dayofweek            # 0 = Monday ... 6 = Sunday
    df['day_name'] = local.dt.day_name()
    df['month'] = local.dt.month
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    df['hour_sin'] = np.sin(2 * np.pi * df['hour'] / 24)  # cyclic encoding of the hour
    df['hour_cos'] = np.cos(2 * np.pi * df['hour'] / 24)
    return df

