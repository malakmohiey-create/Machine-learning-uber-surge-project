# Uber Surge Multiplier Prediction

Machine Learning course project, Helwan National University (Fall 2026/2027).

## Data
Boston Uber & Lyft rides and weather (Nov - Dec 2018). `cab_rides.csv` is too big for GitHub; the notebooks download it from
https://github.com/yunanwu96/Uber-Lyft-Cab-Prices-Prediction-Model

## Files
| Member | Notebook |
|---|---|
| 1 | member1_data_inspection.ipynb |
| 2 | member2_preprocessing.ipynb |
| 3 | member3_eda_features.ipynb |
| 4 | member4_regression_models.ipynb |
| 5 | member5_tuning_xgboost.ipynb |
| 6 | member6_gui.ipynb, app.py |

## Run the app
Run the Member 5 notebook first (it creates `member5_outputs/`), then:
```
pip install -r requirements.txt
streamlit run app.py
```

## Result
Best model: Random Forest (test RMSE 0.1365, R² 0.042) on Lyft rides.
