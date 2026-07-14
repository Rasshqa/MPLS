import json
import sys

file_path = r'd:\MPLS-main\MPLS-main\MPLS\public\data\data_peserta_mpls_lengkap.json'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

result = []
in_string = False
escape = False
for char in text:
    if char == '"' and not escape:
        in_string = not in_string
        result.append(char)
    elif char == '\\' and not escape:
        escape = True
        result.append(char)
    else:
        if in_string and char == '\n':
            result.append(' ')
        else:
            result.append(char)
        escape = False

fixed_text = ''.join(result)

try:
    data = json.loads(fixed_text)
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print('Successfully fixed and formatted JSON!')
except json.JSONDecodeError as e:
    print('Failed to parse after fixing:', e)
    sys.exit(1)
