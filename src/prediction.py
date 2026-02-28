import numpy as np
from sklearn.linear_model import LinearRegression


def predict_next_month_expense(monthly_summary):
    # Convert PeriodIndex to numeric values
    months = np.arange(len(monthly_summary)).reshape(-1, 1)
    expenses = monthly_summary.values

    model = LinearRegression()
    model.fit(months, expenses)

    next_month = np.array([[len(monthly_summary)]])
    prediction = model.predict(next_month)
    slope=model.coef_[0]

    return prediction[0], slope