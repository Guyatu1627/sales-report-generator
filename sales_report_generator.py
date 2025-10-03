import pandas as pd
import matplotlib.pyplot as plt

# 1. Load sales data
df = pd.read_csv("sales.csv")
# Assumes sales.csv has columns: Date, Product, Revenue

# 2. Convert Date column to datetime format
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
# Ensures the Date column is in proper datetime format.
# errors='coerce' will set invalid dates as NaT (Not a Time).

# 3. Check for missing values
print("Missing values:\n", df.isnull().sum())

# Drop rows with missing critical values
df = df.dropna(subset=['Date', 'Revenue'])

# 4. Set Date as index (for resampling)
df = df.set_index('Date')

# 5. Daily revenue summary
daily_summary = df.groupby('Date')['Revenue'].sum().reset_index()

# 6. Weekly revenue summary
weekly_summary = df['Revenue'].resample('W').sum().reset_index()

# 7. Monthly revenue summary
monthly_summary = df['Revenue'].resample('M').sum().reset_index()

# 8. Plot monthly revenue trend
monthly_summary.plot(x='Date', y='Revenue', kind='line', title='Monthly Revenue Trend')
plt.savefig("monthly_revenue_chart.png")

# 9. Save to Excel with multiple sheets
with pd.ExcelWriter("sales_report.xlsx") as writer:
    daily_summary.to_excel(writer, sheet_name="Daily", index=False)
    weekly_summary.to_excel(writer, sheet_name="Weekly", index=False)
    monthly_summary.to_excel(writer, sheet_name="Monthly", index=False)

print("✅ Sales report generated: sales_report.xlsx")
