from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.model import train_models
from src.evaluate import evaluate_model
from src.predict import predict_price
from src.visualization import create_plots

def main():
    # Load data
    data = load_data()
    print("Dataset Loaded\n", data.head())

    # Preprocess
    X_train, X_test, y_train, y_test = preprocess_data(data)

    # Train models
    lr, rf = train_models(X_train, y_train)

    # Predictions
    lr_pred = lr.predict(X_test)
    rf_pred = rf.predict(X_test)

    # Evaluation
    evaluate_model(y_test, lr_pred, "Linear Regression")
    evaluate_model(y_test, rf_pred, "Random Forest")

    # Visualization
    create_plots(data, y_test, rf_pred)

    # Prediction
    price = predict_price(rf)
    print("\nPredicted House Price:", price)

if __name__ == "__main__":
    main()