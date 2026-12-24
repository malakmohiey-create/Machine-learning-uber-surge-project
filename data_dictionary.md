# Data Dictionary – Uber & Lyft Surge Multiplier Prediction

Dataset: Boston Rideshare & Weather data (`cab_rides.csv` and `weather.csv`), covering **26 November 2018 to 18 December 2018** across 12 Boston neighborhoods.

---

## 1. `cab_rides.csv` (693,071 rows × 10 columns)

| Column | Data Type | Missing | Unique | Description |
|---|---|---|---|---|
| `distance` | `float64` | 0 | 549 | Distance between pickup and drop-off points in miles (0.02 – 7.86). |
| `cab_type` | `object` | 0 | 2 | Service provider: `Uber` (385,663 rows) or `Lyft` (307,408 rows). |
| `time_stamp` | `int64` | 0 | 114,335 | Unix timestamp of the ride quote in **milliseconds** (UTC). |
| `destination` | `object` | 0 | 12 | Drop-off neighborhood in Boston. |
| `source` | `object` | 0 | 12 | Pickup neighborhood in Boston. Used as the location key for the weather join. |
| `price` | `float64` | 55,095 (7.95%) | 147 | Estimated ride fare in USD. Missing values belong exclusively to Uber `Taxi` rows. **Excluded from modeling** because surge directly multiplies fare (target leakage). |
| `surge_multiplier` | `float64` | 0 | 7 | **Target variable.** Pricing multiplier applied when demand exceeds supply (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0). Constant at `1.0` for all Uber rows; varies only for Lyft. |
| `id` | `object` | 0 | 693,071 | Unique UUID identifier for each record (dropped before modeling). |
| `product_id` | `object` | 0 | 13 | Provider-specific identifier for the ride tier (redundant with `name`, dropped before modeling). |
| `name` | `object` | 0 | 13 | Ride tier name. For Lyft: `Shared`, `Lyft`, `Lyft XL`, `Lux`, `Lux Black`, `Lux Black XL`. |

---

## 2. `weather.csv` (6,276 rows × 8 columns)

| Column | Data Type | Missing | Unique | Description |
|---|---|---|---|---|
| `temp` | `float64` | 0 | 2,031 | Air temperature in degrees Fahrenheit (°F, range 19.6 – 55.4). |
| `location` | `object` | 0 | 12 | Boston neighborhood matching `source`/`destination` in `cab_rides.csv` (523 readings each). |
| `clouds` | `float64` | 0 | 100 | Cloud cover fraction (0.0 = clear, 1.0 = fully overcast). |
| `pressure` | `float64` | 0 | 1,494 | Atmospheric pressure in millibars / hPa (988.2 – 1035.1). |
| `rain` | `float64` | 5,382 (85.76%) | 437 | Rain volume in inches over the last hour. Missing means no rain was recorded, filled with `0.0`. |
| `time_stamp` | `int64` | 0 | 840 | Unix timestamp of the weather observation in **seconds** (UTC). |
| `humidity` | `float64` | 0 | 55 | Relative humidity as a fraction (0.45 – 0.99). |
| `wind` | `float64` | 0 | 1,331 | Wind speed in mph (0.3 – 18.2). |

---

## 3. Added features

| Column | Description |
|---|---|
| `hour` | hour in Boston time (0-23) |
| `day` | day of month, only used for the train/test groups |
| `day_of_week` | 0 = Monday ... 6 = Sunday |
| `month` | 11 or 12 |
| `is_weekend` | 1 for Saturday and Sunday |
