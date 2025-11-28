import zipfile

zip_path = 'uploads/AutoGSTR.zip'
extract_to = 'uploads/AutoGSTR'

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_to)

print("Extracted successfully!")
