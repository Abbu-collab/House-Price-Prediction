from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

def evaluate_model(y_test, predictions, model_name):
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    result = f"""
{model_name} Performance:
MAE: {mae}
RMSE: {rmse}
R2 Score: {r2}
"""

    print(result)

    with open("outputs/results.txt", "a") as f:
        f.write(result + "\n")