import zipfile
import os

zip_file_path = 'C:\\Users\\Kikke\\Desktop\\MachineLearning\\HousingPrices\\Data\\archive.zip'
extract_folder = 'C:\\Users\\Kikke\\Desktop\\MachineLearning\\HousingPrices\\Data\\'

with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)