import pandas as pd 

Sales_df = pd.read_csv("Kirana_Sales_csv")

last20 = Sales_df.iloc[-20,2:5]

print(last20)
print(last20.shape)



