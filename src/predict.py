import pandas as pd

def predict_price(model):
    sample = pd.DataFrame({
        "area": [1500],
        "bedrooms": [3],
        "bathrooms": [2],
        "age": [10]
    })

    prediction = model.predict(sample)
    return prediction[0]