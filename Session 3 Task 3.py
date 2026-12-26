import pandas as pd 

Sales_df = pd.read_csv("Kirana_Sales_csv")

big_bills = Sales_df[
    ((Sales_df["payment mode"] == "UPI") &
    (Sales_df["qty"] >= 5) & 
    (Sales_df["unit price"] > 200))
    |
    ((Sales_df["payment mode"] == "Card") & 
    (Sales_df["qty"] >= 8))
]

print(big_bills)
print("Total rows:",big_bills.shape[0])