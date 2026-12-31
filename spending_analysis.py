"""Clean messy expense data with pandas, then chart and summarise spending."""

from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

INPUT_FILE = "messy_expenses.csv"
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]


def parse_date(text):
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), date_format)
        except ValueError:
            pass
    return pd.NaT


def clean_data(raw):
    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower()
    df["date"] = pd.to_datetime(df["date"].apply(parse_date))
    df["category"] = df["category"].str.strip().str.title()
    amount = df["amount"].str.replace(r"₹|Rs\.?|,|\s", "", regex=True)
    df["amount"] = pd.to_numeric(amount, errors="coerce")
    df["payment"] = df["payment"].str.strip().str.upper().replace("", "UNKNOWN")

    # Exact repeats (after cleaning) are treated as double entries
    df = df.drop_duplicates()
    df = df[df["date"].notna() & (df["category"] != "") & (df["amount"] > 0)].copy()
    df["month"] = df["date"].dt.strftime("%Y-%m")
    return df.sort_values("date").reset_index(drop=True)


def make_charts(monthly, by_category):
    charts = [
        (monthly, "Monthly spending", "monthly_spending.png"),
        (by_category, "Spending by category", "category_spending.png"),
    ]
    for data, title, file_name in charts:
        plt.figure(figsize=(8, 5))
        data.plot(kind="bar", color="#4C72B0")
        plt.title(title)
        plt.xlabel("")
        plt.ylabel("Amount (Rs)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(file_name, dpi=120)
        plt.show()
        plt.close()


def make_summary(raw_count, df, monthly, by_category):
    total = df["amount"].sum()
    lines = [
        "SPENDING SUMMARY",
        f"Rows read: {raw_count}, rows kept: {len(df)}, removed: {raw_count - len(df)}",
        f"Period: {df['date'].min():%d %b %Y} to {df['date'].max():%d %b %Y}",
        f"Total spent: Rs {total:,.0f}",
        f"Average per month: Rs {monthly.mean():,.0f}",
        f"Highest month: {monthly.idxmax()} (Rs {monthly.max():,.0f})",
        f"Lowest month: {monthly.idxmin()} (Rs {monthly.min():,.0f})",
        f"Top category: {by_category.index[0]} "
        f"(Rs {by_category.iloc[0]:,.0f}, {by_category.iloc[0] / total:.0%} of total)",
    ]
    return "\n".join(lines)


def main():
    try:
        raw = pd.read_csv(INPUT_FILE, dtype=str, keep_default_na=False)
    except FileNotFoundError:
        print(f"{INPUT_FILE} not found. Put it in the same folder as this script.")
        return

    df = clean_data(raw)
    if df.empty:
        print("No usable rows after cleaning.")
        return

    monthly = df.groupby("month")["amount"].sum()
    by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    summary = make_summary(len(raw), df, monthly, by_category)
    print(summary)

    df.to_csv("clean_expenses.csv", index=False)
    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write(summary + "\n")
    make_charts(monthly, by_category)


if __name__ == "__main__":
    main()
