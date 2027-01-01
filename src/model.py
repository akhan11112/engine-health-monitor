from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from load_data import load_train
from features import add_efficiency

data = add_efficiency(load_train())
data["RUL"] = data["RUL"].clip(upper=125)

train = data[data["engine"] <= 80]
check = data[data["engine"] > 80]

model = LinearRegression()
model.fit(train[["efficiency"]], train["RUL"])
predictions = model.predict(check[["efficiency"]])

guess = [train["RUL"].mean()] * len(check)
print("Guessing the average:", mean_absolute_error(check["RUL"], guess))
print("Efficiency model:", mean_absolute_error(check["RUL"], predictions))