from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_models(X_train, y_train):
    lr = LinearRegression()
    rf = RandomForestRegressor()

    lr.fit(X_train, y_train)
    rf.fit(X_train, y_train)

    # SAVE MODEL HERE
    joblib.dump(rf, "models/house_price_model.pkl")

    return lr, rf