import requests
import datetime as dt
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np


# Define function to pick dates
def date_picker():
    # Allow user to specify date ranges while preventing invalid dates or inputs
    while True:
        try:
            start_date = dt.date.fromisoformat(
                str(input("Enter the start date (inclusive) in YYYY-MM-DD format (Minimum 1993-04-01). ")))
        except ValueError:
            print("Invalid date. Please try again.")
        else:
            if start_date < dt.date.fromisoformat("1993-04-01"):
                print("Date is too low. Please try again.")
            elif start_date > dt.date.today():
                print("Date is too high. Please try again.")
            else:
                break
    while True:
        try:
            end_date = dt.date.fromisoformat(str(input("Enter the end date (inclusive) in YYYY-MM-DD format. ")))
        except ValueError:
            print("Invalid date. Please try again.")
        else:
            if end_date < start_date:
                print("End date cannot be less than start date. Please try again.")
            elif end_date > dt.date.today():
                print("Date is too high. Please try again.")
            else:
                break
    # Fetch API given specifications, print error code if error occurs
    request_parameters = {"fields": "record_date,tot_pub_debt_out_amt",
                          "filter": f"record_date:gte:{start_date.isoformat()},record_date:lte:{end_date.isoformat()}",
                          "page[size]": f"{(end_date - start_date).days}"}
    request = requests.get(
        "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny",
        params=request_parameters)
    if request.status_code != 200:
        print(
            f"Error fetching API data (Error code {request.status_code}). Try a smaller range, different dates, or try again.")
        quit()
    return pd.json_normalize(request.json()["data"]), start_date, end_date


# Get dates based on user input
print("Enter dates to create a regression line with.")
debt_df, debt_start, debt_end = date_picker()
print("Enter dates to test the regression line with.")
regression_test_df, regression_start, regression_end = date_picker()

# Set up regression line fitting
x1 = pd.to_datetime(debt_df["record_date"])
y1 = debt_df["tot_pub_debt_out_amt"].to_numpy(float)
graph1_x = np.arange(len(x1))
quadratic_regression = np.polyfit(graph1_x, y1, 2)

# Set up regression line testing
x2 = pd.to_datetime(regression_test_df["record_date"])
y2 = regression_test_df["tot_pub_debt_out_amt"].to_numpy(float)
graph2_x = np.arange(len(x2))

# Plot regression line fitting
fig, (ax1, ax2) = plt.subplots(1, 2)
ax1.plot(x1, y1, label="Debt")
ax1.plot(x1, np.polyval(quadratic_regression, graph1_x),
         label=f"Regression Line\n $R^2$={np.round(np.corrcoef(y1, np.polyval(quadratic_regression, graph1_x))[0, 1] ** 2, 4)}")
ax1.yaxis.set_major_formatter(ticker.ScalarFormatter(useMathText=True))
ax1.yaxis.set_major_locator(ticker.AutoLocator())
ax1.set_ylabel("Money ($)")
ax1.set_xlabel("Date")
ax1.xaxis.set_major_locator(ticker.NullLocator())
ax1.set_title("Regression Line Fit")
ax1.legend()

# Plot regression line testing
ax2.plot(x2, y2, label="Debt")
ax2.plot(x2, np.polyval(quadratic_regression, graph2_x + graph1_x[-1] + 1), label="Regression Line")
ax2.yaxis.set_major_formatter(ticker.ScalarFormatter(useMathText=True))
ax2.yaxis.set_major_locator(ticker.AutoLocator())
ax2.set_xlabel("Date")
ax2.xaxis.set_major_locator(ticker.NullLocator())
ax2.set_title("Regression Line Test")
ax2.legend()
plt.show()