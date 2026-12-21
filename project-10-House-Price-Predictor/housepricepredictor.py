import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt

# Read and prepare data
house_prices = pd.read_csv("house-prices.csv")
x = house_prices.drop("Price", axis=1)
y = house_prices["Price"]

# Split data between testing and training
price_train_x, price_test_x, price_train_y, price_test_y = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=0,
)

# Categorize features for scaling and encoding
numeric_features = ["SqFt", "Bedrooms", "Bathrooms", "Offers"]
categorical_features = ["Brick", "Neighborhood"]

# Scale numbers and convert text to numbers
preprocessor = ColumnTransformer(
    transformers=[
        ("numerical", StandardScaler(), numeric_features),
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ],
)

# Process data and set up model
price_regression = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regression", LinearRegression()),
    ],
)

# Fit data and test accuracyD
price_regression.fit(price_train_x, price_train_y)
price_regression_accuracy = price_regression.score(price_test_x, price_test_y)
print(f"House Price Regression accuracy: {price_regression_accuracy}")

# Graph dataset and regression line
fig, ax = plt.subplots()
ax.scatter(house_prices["Home"], house_prices["Price"], label="Dataset")
ax.plot(
    house_prices["Home"], price_regression.predict(x),
    label="Regression", color="orange",
)
ax.set_xlabel("Home Number")
ax.set_ylabel("Price ($)")
ax.set_title("House Prices")
ax.legend()
plt.show()