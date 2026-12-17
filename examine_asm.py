import re

with open(r'C:\Users\Администратор\Downloads\VIRUS20.ASM', 'rb') as f:
    data = f.read()
print(f'Size: {len(data)} bytes')
# Show hex dump first 100 bytes
print('First 100 bytes (hex):')
for i in range(0, min(100, len(data)), 16):
    hex_part = ' '.join(f'{b:02x}' for b in data[i:i+16])
    ascii_part = ''.join(chr(b) if 32 <= b < 127 else '.' for b in data[i:i+16])
    print(f'{i:04x}: {hex_part:<48} {ascii_part}')
# Try to find readable strings
strings = re.findall(b'[\\x20-\\x7e]{4,}', data)
print(f'\nFound {len(strings)} readable strings (min 4 chars):')
for s in strings[:20]:
    try:
        print(f'  {s.decode("ascii")}')
    except:
        print(f'  {s.decode("utf-8", errors="replace")}')