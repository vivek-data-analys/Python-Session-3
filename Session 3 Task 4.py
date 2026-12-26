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


upi_qty = 5
upi_price = 200
card_qty = 8 

big_query = Sales_df.query(
    '(`payment mode` == "UPI" and qty >= @upi_qty and `unit price` > @upi_price) or '
    '(`payment mode` == "Card" and qty >= @card_qty)'
)


big_query.to_csv("kirana_bigbills.csv", index=False)