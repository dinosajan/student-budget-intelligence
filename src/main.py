from data_loader import load_data
from preprocessing import preprocess
from analysis import monthly_expense, category_expense, calculate_savings
from visualization import plot_monthly_expense, plot_category_expense, plot_savings_trend
from prediction import predict_next_month_expense
from analysis import detect_spike
def main():
    # Load dataset
    df = load_data("../data/expenses.csv")

    # Preprocess data
    df = preprocess(df)

    # Monthly Expense Summary
    print("\n===== Monthly Expense =====")
    monthly = monthly_expense(df)
    print(monthly)
    
    predicted,slope = predict_next_month_expense(monthly)
    print("\n===== Predicted Next Month Expense =====")
    print(round(predicted, 2))
    if slope > 0:
        print("The trend is increasing.")
    elif slope < 0:
        print("The trend is decreasing.")
    else:
        print("The trend is stable.")
    print("\n===== Detected Spikes in Monthly Expense =====")
    spikes = detect_spike(monthly)
    print(spikes)

    # Category-wise Expense Summary
    print("\n===== Category-wise Expense =====")
    print(category_expense(df))

    # Savings Report (Income vs Expense)
    print("\n===== Savings Report =====")
    print(calculate_savings(df))

    # Generate graphs
    plot_monthly_expense(monthly_expense(df))
    plot_category_expense(category_expense(df))
    plot_savings_trend(calculate_savings(df))

    print("\nGraphs saved inside outputs folder.")


if __name__ == "__main__":
    main()