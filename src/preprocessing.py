from sklearn.model_selection import train_test_split

def preprocess_data(data):
    X = data.drop("price", axis=1)
    y = data["price"]

    return train_test_split(X, y, test_size=0.2, random_state=42)