import requests
import datetime as dt
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as ticker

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
request = requests.get("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny",
                       params=request_parameters)
if request.status_code != 200:
    print(
        f"Error fetching API data (Error code {request.status_code}). Try a smaller range, different dates, or try again.")
    quit()
debt_df = pd.json_normalize(request.json()["data"])

# Plot fetched data on a graph
fig, ax = plt.subplots()
ax.plot(pd.to_datetime(debt_df["record_date"]), debt_df["tot_pub_debt_out_amt"].to_numpy(float))
ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
ax.yaxis.set_major_formatter(ticker.ScalarFormatter(useMathText=True))
ax.yaxis.set_major_locator(ticker.AutoLocator())
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.set_xlabel("Date")
ax.set_ylabel("Money ($)")
ax.set_title("U.S. Public Debt ($)")
plt.show()