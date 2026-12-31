# Spending Analysis with pandas

Cleans a messy expenses file with pandas, then creates charts and a short spending summary.

The data in `messy_expenses.csv` is made-up sample data.

## Cleaning steps
- Reads three date formats
- Makes category and payment names consistent
- Removes currency symbols and commas from amounts
- Drops exact repeats and rows with a missing or invalid date, category or amount

## How to run
```
pip install pandas matplotlib
python spending_analysis.py
```

## Summary
```
SPENDING SUMMARY
Rows read: 161, rows kept: 150, removed: 11
Period: 02 Jul 2026 to 28 Dec 2026
Total spent: Rs 79,265
Average per month: Rs 13,211
Highest month: 2026-07 (Rs 18,729)
Lowest month: 2026-12 (Rs 6,818)
Top category: Shopping (Rs 33,344, 42% of total)
```

## Charts
![Monthly spending](monthly_spending.png)
![Spending by category](category_spending.png)
