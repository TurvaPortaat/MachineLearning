import pandas as pd
import os 

extract_folder = r'C:\Users\\Kikke\\Desktop\\MachineLearning\\HousingPrices\\DATA\\'

print(os.listdir(extract_folder))

data_file_path = os.path.join(extract_folder, 'housing.csv')

df = pd.read_csv(data_file_path)

print(df.head())

