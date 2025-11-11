import zipfile
import os

zip_file_path = os.path.join('DATA','archive.zip')
extract_folder = 'DATA'

with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)
    
    
extracted_files = os.listdir(extract_folder)
print("Puretut tiedostot: ", extracted_files)
