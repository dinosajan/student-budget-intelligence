def monthly_expense(df):
    expenses = df[df['type'] == 'Expense']
    summary = expenses.groupby('month')['amount'].sum()
    return summary
def category_expense(df):
    expenses = df[df['type'] == 'Expense']
    summary = expenses.groupby('category')['amount'].sum()
    return summary


def monthly_income_expense(df):
    monthly = df.groupby(['month', 'type'])['amount'].sum().unstack().fillna(0)
    return monthly


def calculate_savings(df):
    monthly = df.groupby(['month', 'type'])['amount'].sum().unstack().fillna(0)
    monthly['Savings'] = monthly.get('Income', 0) - monthly.get('Expense', 0)
    return monthly

def detect_spike(monthly_summary):
    avg = monthly_summary.mean()
    threshold = avg * 1.2
    spikes = monthly_summary[monthly_summary > threshold]
    return spikes