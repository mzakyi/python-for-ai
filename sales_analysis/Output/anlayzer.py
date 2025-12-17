import os
import pandas as pd
import json
from helpers import calculate_total_sales, format_currency

# Read CSV sales data
data_path = "/Users/zakyimohammed/MachineLearningAPP/PythonProjects/sales_analysis/data/sales.csv"
df = pd.read_csv(data_path)

totals= []

for index, row in df.iterrows():
    total = calculate_total_sales(row['quantity'], row['price'])
    totals.append(total)
    
df['total'] = totals

print("Sales Data:")
for index, row in df.iterrows():
    formatted_total = format_currency(row['total'])
    print(f"{row['product']}:{formatted_total}")


grand_total = sum(totals)
formatted_grand_total = format_currency(grand_total)
print(f"\nGrand Total Sales: {formatted_grand_total}")


#Create a folder directory 
os.makedirs("Output", exist_ok=True)

#Save the modified DataFrame to different formats Eg. JSON and Excel
df.to_json("Output/sales_with_totals.json", orient="records", lines=True)
df.to_excel("Output/sales_with_totals.xlsx", index=False)



