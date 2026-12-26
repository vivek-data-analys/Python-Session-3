import numpy as  np 
import pandas as  pd 


Sales_df = pd.read_csv("Kirana_Sales_csv")




first50 = Sales_df.loc[0:49, ["Bil id", "Product", "qty"]]

print(first50)
print(first50.shape)




