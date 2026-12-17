import zipfile, os

zip_path = r'C:\Users\Администратор\Downloads\Файлы.zip'
with zipfile.ZipFile(zip_path, 'r') as z:
    print("Archive contents:")
    for name in z.namelist():
        print(f"  - {name}")
    # Read first file
    first = z.namelist()[0]
    data = z.read(first)
    print(f"\nFirst file: {first}, size: {len(data)} bytes")
    # Try decode
    for enc in ['utf-8', 'cp1251', 'latin-1']:
        try:
            text = data.decode(enc)
            print(f"\nDecoded as {enc} (first 300 chars):")
            print(text[:300])
            break
        except:
            print(f"Cannot decode as {enc}")