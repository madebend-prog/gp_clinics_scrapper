import os 
import csv

base_dir = os.path.dirname(os.path.abspath(__file__))

def export(result, filename = 'output/clinics.csv'):
    if not result:
        print('No data to export')
        return
    os.makedirs('output', exist_ok= True)

    fieldnames = result[0].keys()
    file_path = os.path.join(base_dir, filename)
    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(result)
    print(f'{len(result)} records saved to {filename}')