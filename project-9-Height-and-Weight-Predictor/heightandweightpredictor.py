import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import numpy as np
import matplotlib.pyplot as plt

# Set up models and data
male_regression = LinearRegression()
female_regression = LinearRegression()
data = pd.read_csv("height-weight.csv")
male_data = data[data["Gender"] == "Male"].drop("Gender", axis=1)
female_data = data[data["Gender"] == "Female"].drop("Gender", axis=1)

# Split training and testing data
male_train_x, male_test_x, male_train_y, male_test_y = train_test_split(
    np.asarray(male_data["Height"]).reshape(-1, 1), np.asarray(male_data["Weight"]),
    test_size=0.2, random_state=0,
)
female_train_x, female_test_x, female_train_y, female_test_y = train_test_split(
    np.asarray(female_data["Height"]).reshape(-1, 1),
    np.asarray(female_data["Weight"]), test_size=0.2, random_state=0,
)

# Fit models to data
male_regression.fit(male_train_x, male_train_y)
female_regression.fit(female_train_x, female_train_y)

# Test model accuracy and print accuracy results
male_accuracy = male_regression.score(male_test_x, male_test_y)
female_accuracy = female_regression.score(female_test_x, female_test_y)
print(f"Male regression accuracy: {male_accuracy}")
print(f"Female regression accuracy: {female_accuracy}")

# Set up graph X values
male_graph_x = np.arange(
    male_data["Height"].min().round(),
    male_data["Height"].max().round() + 1,
    1,
)
female_graph_x = np.arange(
    female_data["Height"].min().round(),
    female_data["Height"].max().round() + 1,
    1,
)

# Graph male data and regression
fig, (ax1, ax2) = plt.subplots(1, 2)
ax1.scatter(male_data["Height"], male_data["Weight"], label="Dataset", color="blue")
ax1.plot(
    male_graph_x,
    male_regression.coef_[0] * male_graph_x + male_regression.intercept_,
    label="Regression", color="orange", linewidth=5,
)
ax1.set_xlabel("Height (in)")
ax1.set_ylabel("Weight (lbs)")
ax1.set_title("Height & Weight of Males")
ax1.legend()

# Graph female data and regression
ax2.scatter(female_data["Height"], female_data["Weight"], label="Dataset", color="pink")
ax2.plot(
    female_graph_x,
    female_regression.coef_[0] * female_graph_x + female_regression.intercept_,
    label="Regression", color="orange", linewidth=5,
)
ax2.set_xlabel("Height (in)")
ax2.set_ylabel("Weight (lbs)")
ax2.set_title("Height & Weight of Females")
ax2.legend()

# Show graph
plt.show()