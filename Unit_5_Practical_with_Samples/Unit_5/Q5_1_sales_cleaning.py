# Name: Priyanshu MIshra | ERP: 11048 | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = [
[1,"2026-01-01","North","Food","Rice",5,50],
[2,"2026-01-02","South","Clothing","Shirt",3,400],
[3,"2026-01-03","East","Food","Milk",10,30],
[4,"2026-01-04","West","Electronics","Mouse",2,500],
[5,"2026-01-05","North","Food","Wheat",6,40],
[6,"2026-01-06","South","Clothing","Jeans",2,800],
[7,"2026-01-07","East","Electronics","Keyboard",1,900],
[8,"2026-01-08","West","Food","Oil",4,150],
[9,"2026-01-09","North","Clothing","Shoes",2,1000],
[10,"2026-01-10","South","Electronics","Monitor",1,7000],
[11,"2026-01-11","East","Food","Rice",8,50],
[12,"2026-01-12","West","Clothing","Shirt",4,400],
[13,"2026-01-13","North","Electronics","Mouse",3,500],
[14,"2026-01-14","South","Food","Milk",12,30],
[15,"2026-01-15","East","Clothing","Jeans",2,800],
[16,"2026-01-16","West","Electronics","Keyboard",2,900]
]
df = pd.DataFrame(data, columns=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"])
df.loc[2, "Units_Sold"] = np.nan
df.loc[5, "Region"] = np.nan
df.loc[7, "Unit_Price"] = np.nan
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original data:\n", df)
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price
print("\nCleaned data:\n", df)
print("\nUsing loc:\n", df.loc[df["Total_Sales"] > 1000, ["Order_ID","Total_Sales"]])
print("\nUsing iloc:\n", df.iloc[:5])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
print("\nDescription:\n", df.describe())
df.to_csv("cleaned_sales.csv", index=False)
print("Saved cleaned_sales.csv")
