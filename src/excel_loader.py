#Loading Necessary Librarieries
import pandas as pd
import os 

#Function to Load Excel File
def load_excel_data(file_path):
    return pd.read_excel(file_path)

#Loading the data

file_path = (r"C:\Users\Sharm\OneDrive\Desktop\Govt_Scheme_Project\data\SCHOLARSHIPS.xlsx")
df = load_excel_data(file_path)

print(df.head())
print("Shape:", df.shape)
print(df.columns.tolist())




