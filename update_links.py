import json
import sys

links = {
    "widyatama": "https://chat.whatsapp.com/En4lWJvfFEuLT4MGkBf0nV?s=cl&p=a&mlu=2",
    "dirgantara": "https://chat.whatsapp.com/IgyvNJbkvvyJ3mzISwGWQP?s=cl&p=a&mlu=0",
    "prakasa": "https://chat.whatsapp.com/DRBRf74BVd10riGxylc5rK?s=cl&p=a&mlu=1&amv=2",
    "yudisthara": "https://chat.whatsapp.com/EcktErN6pua554qSDHIyaK?s=cl&p=a&mlu=4",
    "satyawira": "https://chat.whatsapp.com/INAuopRXlDf1WJaO7KipMl",
    "pitaloka": "https://chat.whatsapp.com/H9HEuCT89oZ2kzP3N9kbr3?s=cl&p=a&ilr=2&amv=0",
    "swaraloka": "https://chat.whatsapp.com/HIcEWwp10JJ3q9R5GVG9oJ",
    "laskara": "https://chat.whatsapp.com/CaQxuqetiEOChsvvbu3seg?s=cl&p=a&mlu=2&amv=3",
    "arkana": "https://chat.whatsapp.com/LKPoaRpePj88k2EvlkTf07?s=cl&p=a&ilr=2",
    "cakrabuana": "https://chat.whatsapp.com/HssVJfk4d6M5GTOe5M61Tq?s=cl&p=a&mlu=1",
    "jagrabuala": "https://chat.whatsapp.com/En4lWJvfFEuLT4MGkBf0nV?s=cl&p=a&mlu=2",
    "mahaprana": "https://chat.whatsapp.com/KOBCxLTXyzsLukZZl1Bgzd?s=cl&p=a&ilr=1",
    "arunika": "https://chat.whatsapp.com/ECOYFKw3SKkFJE7JRg1xXj?s=cl&p=a&ilr=1&amv=1",
    "prakerti": "https://chat.whatsapp.com/FcFooX34GhDJzVxLG9z8jO",
    "nirmala": "https://chat.whatsapp.com/Kk2A0Cz7Z3SCRceWao7NQK?s=cl&p=a&mlu=0",
    "adistira": "https://chat.whatsapp.com/CXRANPBAdF3KtcIkT7iITu",
    "larastika": "https://chat.whatsapp.com/Dj4DumznCzp5mOlOZUz6ny?s=cl&p=a&mlu=4",
    "wiratama": "https://chat.whatsapp.com/ICGKh3SUX7XKzXW9iBhDeT",
    "artasena": "https://chat.whatsapp.com/KvHCiBvRfS239JNku3A74z"
}

file_path = r'd:\MPLS-main\MPLS-main\MPLS\public\data\master_kelompok.json'

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for key, link in links.items():
    if key in data:
        data[key]['link_wa'] = link
    else:
        print(f"Warning: Key {key} not found in {file_path}")

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4)

print("Updated links successfully!")
