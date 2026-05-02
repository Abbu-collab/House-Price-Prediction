import matplotlib.pyplot as plt
import seaborn as sns

def create_plots(data, y_test, predictions):
    sns.pairplot(data)
    plt.savefig("images/pairplot.png")

    plt.figure()
    sns.heatmap(data.corr(), annot=True)
    plt.savefig("images/heatmap.png")

    plt.figure()
    plt.scatter(y_test, predictions)
    plt.xlabel("Actual Price")
    plt.ylabel("Predicted Price")
    plt.title("Actual vs Predicted")
    plt.savefig("images/prediction.png")