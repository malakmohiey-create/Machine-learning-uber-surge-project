# # Uber Surge Multiplier Prediction

Machine Learning course project, Helwan National University (Fall 2026/2027).

We predict the surge multiplier of a ride from the trip, time and weather (regression).

## Data
Boston Uber & Lyft rides (693,071 rows) and weather (6,276 rows), Nov - Dec 2018.
`cab_rides.csv` is too big for this repo: put it in `data/raw/` next to `weather.csv`.
Copy used: https://github.com/yunanwu96/Uber-Lyft-Cab-Prices-Prediction-Model

Uber surge is always 1.0 in this data, so the models are trained on Lyft rides (307,387 after removing duplicates).

## Run
```
pip install -r requirements.txt
jupyter notebook          # run notebooks/ 01 to 05 in order
streamlit run app.py
```

## Results (test set)
| Model (tuned) | MSE | RMSE | R² |
|---|---|---|---|
| Random Forest (final) | 0.01871 | 0.1368 | 0.038 |
| XGBoost | 0.01873 | 0.1369 | 0.037 |
| Lasso | 0.01890 | 0.1375 | 0.029 |

The final model was chosen by cross-validation on the training data.

R² is low: about 93% of rides have no surge and the data has nothing about drivers or demand at the moment of the request.

## Team
| Member | ID | Part |
|---|---|---|
|  |  | Data understanding |
|  |  | Preprocessing |
|  |  | EDA and features |
|  |  | Regression models |
|  |  | Tuning and XGBoost |
|  |  | GUI and integration |
Machine-learning-uber-surge-project
