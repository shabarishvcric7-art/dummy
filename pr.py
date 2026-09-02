import pandas as pd 


df = pd.read_excel(r"C:\Users\SV13\Downloads\simple_datasheet.xlsx", engine="openpyxl", header=None)
print(df.iloc[0].to_string(index=False))
print(df.iloc[1,1])
print(df[0].to_string(index=False))

