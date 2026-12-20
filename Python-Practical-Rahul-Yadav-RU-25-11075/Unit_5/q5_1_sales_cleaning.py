# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 5
# Question: 5.1

"""End-to-End Sales Data Cleaning & Aggregation"""
import numpy as np
import pandas as pd

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1015, 1003],
    "Date": ["2026-01-05", "2026-01-07", "2026-01-10", "2026-01-12", "2026-01-15",
             "2026-01-18", "2026-01-20", "2026-01-22", "2026-01-25", "2026-01-27",
             "2026-01-29", "2026-02-01", "2026-02-03", "2026-02-05", "2026-02-07",
             "2026-02-07", "2026-01-10"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North",
               np.nan, "East", "West", "North", "South", "East", "East", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan,
                 "Electronics", "Clothing", "Grocery", "Grocery", "Grocery"],
    "Product": ["Laptop", "Jacket", "Rice", "Phone", "Shirt", "Oil", "Tablet", "Jeans",
                "Wheat", "Camera", "Saree", "Sugar", "Monitor", "Kurta", "Tea", "Tea", "Rice"],
    "Units_Sold": [5, 12, 40, 8, 25, 30, np.nan, 18, 50, 3, 14, 60, 6, 22, 35, 35, 40],
    "Unit_Price": [55000, 2500, 60, 20000, 900, 150, 30000, 1500, 45, np.nan, 3500, 48, 12000, 800, 250, 250, 60],
}


def main():
    df = pd.DataFrame(data)
    df["Date"] = pd.to_datetime(df["Date"])
    print("Raw shape:", df.shape, "| Duplicates:", df.duplicated().sum())
    print("Missing values:\n", df.isna().sum(), "\n")

    # Cleaning
    df = df.drop_duplicates().reset_index(drop=True)
    for col in ("Units_Sold", "Unit_Price"):
        df[col] = df[col].fillna(df[col].median())
    for col in ("Region", "Category"):
        df[col] = df[col].fillna(df[col].mode()[0])
    print("After cleaning:", df.shape, "| Missing:", int(df.isna().sum().sum()))

    # Series arithmetic (index-aligned)
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    # loc / iloc
    print("\nHigh-value orders (loc, Total_Sales > 100000):")
    print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
    print("\nFirst 3 rows, first 4 columns (iloc):")
    print(df.iloc[:3, :4])

    # Grouped summaries
    print("\nSales by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
    print("\nSales by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
    print("\nDescribe:")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

    df.to_csv("cleaned_sales.csv", index=False)


if __name__ == "__main__":
    main()
