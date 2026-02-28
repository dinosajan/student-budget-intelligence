import matplotlib.pyplot as plt


def plot_monthly_expense(summary):
    summary.plot(kind='bar')
    plt.title("Monthly Expense")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig("../outputs/monthly_expense.png")
    plt.close()


def plot_category_expense(summary):
    summary.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Category-wise Expense Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("../outputs/category_expense.png")
    plt.close()


def plot_savings_trend(savings_df):
    savings_df['Savings'].plot(marker='o')
    plt.title("Monthly Savings Trend")
    plt.xlabel("Month")
    plt.ylabel("Savings")
    plt.tight_layout()
    plt.savefig("../outputs/savings_trend.png")
    plt.close()