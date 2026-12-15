import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

# load data (uber.csv must be in the same folder as this file)
folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "uber.csv"))
print("Data loaded:", df.shape)

# pre-process
df = df.dropna()
df = df.drop(['key', 'Unnamed: 0'], axis=1, errors='ignore')

# identify outliers
sns.boxplot(x=df['fare_amount'])
plt.title("Outliers in fare_amount")
plt.savefig(os.path.join(folder, "boxplot.png"))
plt.show(block=False)
plt.pause(2)
plt.close()

q1 = df['fare_amount'].quantile(0.25)
q3 = df['fare_amount'].quantile(0.75)
iqr = q3 - q1
low = q1 - 1.5 * iqr
high = q3 + 1.5 * iqr
outliers = df[(df['fare_amount'] < low) | (df['fare_amount'] > high)]
print("Number of outliers:", len(outliers))

# remove outliers and invalid values
df = df[(df['fare_amount'] > 0) & (df['fare_amount'] < 100)]
df = df[(df['passenger_count'] > 0) & (df['passenger_count'] <= 6)]
df = df[(df['pickup_latitude'].between(-90, 90)) & (df['dropoff_latitude'].between(-90, 90))]
df = df[(df['pickup_longitude'].between(-180, 180)) & (df['dropoff_longitude'].between(-180, 180))]
print("Data after removing outliers:", df.shape)

# new features
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])
df['hour'] = df['pickup_datetime'].dt.hour
df = df.drop('pickup_datetime', axis=1)

df['distance'] = np.sqrt(
    (df['dropoff_latitude'] - df['pickup_latitude'])**2 +
    (df['dropoff_longitude'] - df['pickup_longitude'])**2
)

# check correlation
plt.figure(figsize=(10, 7))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.savefig(os.path.join(folder, "heatmap.png"))
plt.show(block=False)
plt.pause(2)
plt.close()
print("Correlation with fare:")
print(df.corr(numeric_only=True)['fare_amount'])

# split data
X = df.drop('fare_amount', axis=1)
y = df['fare_amount']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# linear regression
lr = LinearRegression()
lr.fit(X_train, y_train)
p1 = lr.predict(X_test)
print("\nLinear Regression")
print("R2 Score:", r2_score(y_test, p1))
print("RMSE:", np.sqrt(mean_squared_error(y_test, p1)))

# random forest regression
rf = RandomForestRegressor(n_estimators=10, random_state=42)
rf.fit(X_train, y_train)
p2 = rf.predict(X_test)
print("\nRandom Forest Regression")
print("R2 Score:", r2_score(y_test, p2))
print("RMSE:", np.sqrt(mean_squared_error(y_test, p2)))

# compare the two models
if r2_score(y_test, p2) > r2_score(y_test, p1):
    print("\nRandom Forest performs better")
else:
    print("\nLinear Regression performs better")