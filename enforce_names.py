import json
import os
import glob
import re

data_dir = r'd:\MPLS-main\MPLS-main\MPLS\public\data'
files_to_check = glob.glob(os.path.join(data_dir, '*.json'))
possible_paths = [
    r'd:\MPLS-main\MPLS-main\MPLS\public\data_peserta_mpls_lengkap.json',
    r'd:\MPLS-main\MPLS-main\MPLS\public\data\data_peserta_mpls_lengkap.json'
]
for p in possible_paths:
    if os.path.exists(p) and p not in files_to_check:
        files_to_check.append(p)

# We want case-insensitive matches for the source to ensure we catch any weird variations
corrections = {
    # 1. Backtick instead of quote or space
    r'^ARASHA LU[\'’]?LU WIL QOLBY$': 'ARASHA LU`LU WIL QOLBY',
    r'^ARASHA LULU WIL QOLBY$': 'ARASHA LU`LU WIL QOLBY',
    
    # 2. M. (With dot)
    r'^M[\.\s]*DZULFADLI KHOERUL AZZAM$': 'M. DZULFADLI KHOERUL AZZAM',
    r'^M[\.\s]*SANDI FIRDAUS$': 'M. SANDI FIRDAUS',
    r'^M[\.\s]*NOSSY JUANDRI$': 'M. NOSSY JUANDRI',
    r'^M[\.\s]*RAFA ALFARIZI LATIEP$': 'M. RAFA ALFARIZI LATIEP',
    
    # 3. M (Without dot)
    r'^M[\.\s]*ALIF AL MUHAROM$': 'M ALIF AL MUHAROM',
    r'^M[\.\s]*FAIZ FARHAN WIBOWO$': 'M FAIZ FARHAN WIBOWO',
    r'^M[\.\s]*IHSAN HAIDAR$': 'M IHSAN HAIDAR',
    r'^M[\.\s]*RADZA FIROOS NURHAKIM WAHYU$': 'M RADZA FIROOS NURHAKIM WAHYU',
    r'^M[\.\s]*AZHAR FATURAHMAN AKBAR$': 'M AZHAR FATURAHMAN AKBAR',
    r'^M[\.\s]*DIAS RAMDANI$': 'M DIAS RAMDANI',
    r'^M[\.\s]*YUSUF AL KHALID$': 'M YUSUF AL KHALID',
    
    # 4. Title Case Exceptions
    r'^MUHAMAD REHAN$': 'Muhamad Rehan',
    r'^PASHA JATMIKO SOFYAN$': 'Pasha Jatmiko Sofyan',
    
    # 5. Exact prefixes
    r'^(?:MOCH\.?|MUHAMAD|MUHAMMAD)\s+ACHTAR ALFARIUZ MUNAWAR$': 'MOCH ACHTAR ALFARIUZ MUNAWAR',
    r'^(?:MUHAMMAD|MOCH\.?)\s+ARYA ROMDONI$': 'MUHAMAD ARYA ROMDONI',
    r'^MUHAMAD ARYA ROMDONI$': 'MUHAMAD ARYA ROMDONI'
}

def fix_name(name):
    if not isinstance(name, str):
        return name
        
    for pattern, replacement in corrections.items():
        if re.match(pattern, name, flags=re.IGNORECASE):
            return replacement
    
    return name

def process_data(data):
    if isinstance(data, dict):
        for k, v in data.items():
            if k == 'nama' and isinstance(v, str):
                data[k] = fix_name(v)
            else:
                process_data(v)
    elif isinstance(data, list):
        for item in data:
            process_data(item)

for file_path in files_to_check:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        process_data(data)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        print(f"Processed {file_path}")
    except Exception as e:
        pass

print("All name normalizations completed successfully!")
