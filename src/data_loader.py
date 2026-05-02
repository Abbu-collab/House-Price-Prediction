import pandas as pd
import numpy as np

def load_data():
    np.random.seed(42)
    size = 500

    area = np.random.randint(500, 3000, size)
    bedrooms = np.random.randint(1, 5, size)
    bathrooms = np.random.randint(1, 4, size)
    age = np.random.randint(0, 30, size)

    # REALISTIC PRICE FORMULA
    price = (
        area * 3000 +
        bedrooms * 50000 +
        bathrooms * 30000 -
        age * 10000 +
        np.random.randint(-50000, 50000, size)  # noise
    )

    data = pd.DataFrame({
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "age": age,
        "price": price
    })
    data.to_csv("data/housing_data.csv", index=False)
    return data