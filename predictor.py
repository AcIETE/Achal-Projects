import streamlit as st
st.title('Stock Prediction App')

# You can add more Streamlit components here later
st.write("This is a placeholder for your stock prediction application.")

import yfinance as yf
import pandas as pd

def load_data(ticker):
    data = yf.Ticker(ticker)
    data = data.history(period="max")
    data = data.loc["2010-06-29":].copy()
    return data

ticker_symbol = 'TSLA'
stock_data = load_data(ticker_symbol)

st.write(f"## Historical Data for {ticker_symbol.upper()}")
st.dataframe(stock_data.head())

def add_features(data):
    data["Tomorrow"] = data["Close"].shift(-1)
    data["Target"] = (data['Tomorrow'] > data['Close']).astype(int)

    horizons = [2, 5, 60, 250, 1000]
    new_predictors = []

    for horizon in horizons:
        rolling_averages = data.rolling(horizon).mean()

        ratio_column = f"Close_ratio_{horizon}"
        data[ratio_column] = data["Close"] / rolling_averages["Close"]

        trend_column = f"Trend_{horizon}"
        data[trend_column] = data["Close"].shift(1).rolling(horizon).sum()

        new_predictors.extend([ratio_column, trend_column])

    data = data.dropna()
    return data, new_predictors

stock_data, new_predictors = add_features(stock_data)

st.write(f"## Historical Data for {ticker_symbol.upper()} with Features")
st.dataframe(stock_data.head())

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score

# Define the model
model = RandomForestClassifier(n_estimators=200, min_samples_split=50, random_state=1)

def predict(train, test, predictors, model):
    model.fit(train[predictors], train["Target"])
    preds = model.predict_proba(test[predictors])[:, 1]
    preds[preds >= 0.6] = 1
    preds[preds < 0.6] = 0
    preds = pd.Series(preds, index=test.index, name="Predictions")
    combined = pd.concat([test["Target"], preds], axis=1)
    return combined

def backtest(data, model, predictors, start=2500, step=250):
    all_predictions = []

    for i in range(start, data.shape[0], step):
        train = data.iloc[0:i].copy()
        test = data.iloc[i:(i+step)].copy()
        predictions = predict(train, test, predictors, model)
        all_predictions.append(predictions)

    return pd.concat(all_predictions)

# Run backtest
predictions = backtest(stock_data, model, new_predictors)

st.write("## Model Predictions Summary")
st.write("### Prediction Counts:")
st.dataframe(predictions["Predictions"].value_counts())
st.write("### Precision Score:")
st.write(precision_score(predictions["Target"], predictions["Predictions"]))

st.sidebar.header("Stock Prediction Settings")

ticker_symbol = st.sidebar.text_input("Enter Stock Ticker (e.g., TSLA)", 'TSLA')

n_estimators_input = st.sidebar.number_input("Number of Estimators", min_value=50, max_value=500, value=200, step=50)
min_samples_split_input = st.sidebar.number_input("Min Samples Split", min_value=10, max_value=200, value=50, step=10)
prediction_threshold_input = st.sidebar.slider("Prediction Probability Threshold", min_value=0.5, max_value=0.9, value=0.6, step=0.05)


# Reload data based on user input
stock_data = load_data(ticker_symbol)
stock_data, new_predictors = add_features(stock_data)

# Define the model with user-defined parameters
model = RandomForestClassifier(n_estimators=int(n_estimators_input), min_samples_split=int(min_samples_split_input), random_state=1)

def predict_with_threshold(train, test, predictors, model, threshold):
    model.fit(train[predictors], train["Target"])
    preds = model.predict_proba(test[predictors])[:, 1]
    preds[preds >= threshold] = 1
    preds[preds < threshold] = 0
    preds = pd.Series(preds, index=test.index, name="Predictions")
    combined = pd.concat([test["Target"], preds], axis=1)
    return combined

def backtest_interactive(data, model, predictors, threshold, start=2500, step=250):
    all_predictions = []

    for i in range(start, data.shape[0], step):
        train = data.iloc[0:i].copy()
        test = data.iloc[i:(i+step)].copy()
        predictions = predict_with_threshold(train, test, predictors, model, threshold)
        all_predictions.append(predictions)

    return pd.concat(all_predictions)

# Run backtest with interactive parameters
predictions = backtest_interactive(stock_data, model, new_predictors, prediction_threshold_input)

st.write("## Model Predictions Summary")
st.write("### Prediction Counts:")
st.dataframe(predictions["Predictions"].value_counts())
st.write("### Precision Score:")
st.write(precision_score(predictions["Target"], predictions["Predictions"]))

st.write("## Historical Stock Prices")
st.line_chart(stock_data['Close'])

st.write("## Target vs. Predictions")
st.line_chart(predictions[['Target', 'Predictions']])
