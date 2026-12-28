print ("Please make sure 'encrypted_text.txt and deciphered_text.txt are clear before use")
print ("Enter encryption number 1 (must be a non-negative integer), type END in new line when finished)")

Shift1 = []
while True:
    line = input()
    if line.strip() == "END":
        break
    Shift1.append(line)
shift1 = int("".join(map(str, Shift1)))

print ("Enter encryption number 2 (must be a non-negative integer), type END in new line when finished)")

Shift2 = []
while True:
    line = input()
    if line.strip() == "END":
        break
    Shift2.append(line)
shift2 = int("".join(map(str, Shift2)))



from pathlib import Path

file_path = Path(__file__).resolve().parent / "raw_text.txt"
lines = []

with file_path.open("r", encoding="utf-8") as file:
     lines = [line.rstrip("\r\n") for line in file]


def convert_char(char):
    if 'a' <= char <= 'n':
        return ord(char) - 96 + (shift1 * shift2)
    elif 'o' <= char <= 'z':
        return ord(char) - 96 - (shift1 + shift2)
    elif 'A' <= char <= 'M':
        return ord(char) - 38 - (shift1)
    elif 'N' <= char <= 'Z':
        return ord(char) - 38 + (shift2 * shift2)
    elif '0' <= char <= '9':
        return (ord(char)) + 5 + (shift1 - shift2)
    else:
        return char                      

all_converted = []
for line in lines:
    converted = [convert_char(char) for char in line]
    all_converted.append(converted)


all_wrapped = []
for line_list in all_converted:     
    wrapped = []                     
    for x in line_list:                  
        if isinstance(x, int):
            wrapped.append(((x - 1) % 62) + 1)
        elif isinstance(x, str) and x.isdigit():
            wrapped.append(((int(x) - 1) % 62) + 1)
        else:
            wrapped.append(x)
    all_wrapped.append(wrapped) 
   

all_encrypted = []
for line in all_wrapped:
    encrypted = []
    for item in line:
        if isinstance(item, int):
            if 1 <= item <= 26:
                encrypted.append(chr(item + 96))   
            elif 27 <= item <= 52:
                encrypted.append(chr(item + 38))   
            elif 53 <= item <= 62:
                encrypted.append(chr(item - 5))    
        else:
            encrypted.append(item)   
    all_encrypted.append("".join(encrypted))             

from pathlib import Path

script_dir = Path(__file__).resolve().parent
out_path = script_dir / "encrypted_text.txt"
print("Saving to:", out_path)

with out_path.open("w", encoding="utf-8") as file:
    file.writelines(f"{line}\n" for line in all_encrypted)

print ("Enter decipher number 1 (encryption number 1 used to encrypt text), type END in new line when finished)")
sHIFT1 = []
while True:
    line = input()
    if line.strip() == "END":
        break
    sHIFT1.append(line)
SHIFT1 = int("".join(map(str, sHIFT1)))

print ("Enter decipher number 2 (encryption number 2 used to encrypt text), type END in new line when finished)")

sHIFT2 = []
while True:
    line = input()
    if line.strip() == "END":
        break
    sHIFT2.append(line)
SHIFT2 = int("".join(map(str, sHIFT2)))

from pathlib import Path

file_path = Path(__file__).resolve().parent / "encrypted_text.txt"
lines = []

with file_path.open("r", encoding="utf-8") as file:
    for line in file:
        lines.append(line)


def convert_encrypt(char):
    if 'a' <= char <= 'z':
        return str(ord(char) - 96)  
    elif 'A' <= char <= 'Z':
        return str(ord(char) - 38)
    elif '0' <= char <= '9':
        return (ord(char) + 5)
    else:
        return char                      

all_convert_encrypted = []
for line in lines:
    convert_encrypted = [convert_encrypt(char) for char in line]
    all_convert_encrypted.append(convert_encrypted)

rules = [
    (1, 14, (SHIFT1 * SHIFT2)),          
    (15, 26, -(SHIFT1 + SHIFT2)),         
    (27, 39, -(SHIFT1)),         
    (40, 52, (SHIFT2 * SHIFT2)), 
    (53, 62, (SHIFT1 - SHIFT2))
]

def unwrap_and_unshift_all(x: int) -> list[int]:
    matches = []
    for low, high, s in rules:
        candidate = ((x - 1 - s) % 62) + 1
        if low <= candidate <= high:
            matches.append(candidate)
    if not matches:
        raise ValueError(f"No valid original value found for {x}")
    return matches

def num_to_char(n: int) -> str:
    if 1 <= n <= 26:
        return chr(ord('a') + n - 1)
    elif 27 <= n <= 52:
        return chr(ord('A') + n - 27)
    elif 53 <= n <= 62:
        return chr(ord('0') + n - 53)
    return str(n)

    
from pathlib import Path

version_1 = []
version_2 = []

for line_list in all_convert_encrypted:
    line_1 = []
    line_2 = []
    for x in line_list:
        if isinstance(x, int) or (isinstance(x, str) and x.isdigit()):
            matches = unwrap_and_unshift_all(int(x))
            chars = [num_to_char(m) for m in matches]
            line_1.append(chars[0])
            line_2.append(chars[-1])
        else:
            line_1.append(x)
            line_2.append(x)
    version_1.append("".join(line_1))
    version_2.append("".join(line_2))

script_dir = Path(__file__).resolve().parent
out_path = script_dir / "deciphered_text.txt"
print("Saving to:", out_path)

with out_path.open("w", encoding="utf-8") as file:
    file.write("=== Option 1 ===\n")
    file.writelines(f"{line.rstrip(chr(13) + chr(10))}\n" for line in version_1)
    file.write("\n=== Option 2 ===\n")
    file.writelines(f"{line.rstrip(chr(13) + chr(10))}\n" for line in version_2)

from pathlib import Path

script_dir = Path(__file__).resolve().parent
og_path = script_dir / "raw_text.txt" 

from itertools import zip_longest
from pathlib import Path

script_dir = Path(__file__).resolve().parent
file_path = script_dir / "encrypted_text.txt"

with file_path.open("r", encoding="utf-8") as file:
    lines = [line.rstrip("\r\n") for line in file]

def convert_encrypt(char):
    if 'a' <= char <= 'z':
        return ord(char) - 96
    elif 'A' <= char <= 'Z':
        return ord(char) - 38
    elif '0' <= char <= '9':
        return ord(char) + 5
    else:
        return char

all_convert_encrypted = [[convert_encrypt(char) for char in line] for line in lines]

rules = [
    (1, 14, (SHIFT1 * SHIFT2)),
    (15, 26, -(SHIFT1 + SHIFT2)),
    (27, 39, -SHIFT1),
    (40, 52, (SHIFT2 * SHIFT2)),
    (53, 62, (SHIFT1 - SHIFT2)),
]

def unwrap_and_unshift_all(x: int) -> list[int]:
    matches = []
    for low, high, s in rules:
        candidate = ((x - 1 - s) % 62) + 1
        if low <= candidate <= high:
            matches.append(candidate)
    if not matches:
        raise ValueError(f"No valid original value found for {x}")
    return matches

def num_to_char(n: int) -> str:
    if 1 <= n <= 26:
        return chr(ord('a') + n - 1)
    elif 27 <= n <= 52:
        return chr(ord('A') + n - 27)
    elif 53 <= n <= 62:
        return chr(ord('0') + n - 53)
    return str(n)

version_1 = []
version_2 = []

for line_list in all_convert_encrypted:
    line_1 = []
    line_2 = []
    for x in line_list:
        if isinstance(x, int):
            matches = unwrap_and_unshift_all(x)
            chars = [num_to_char(m) for m in matches]
            line_1.append(chars[0])
            line_2.append(chars[-1])
        else:
            line_1.append(x)
            line_2.append(x)
    version_1.append("".join(line_1))
    version_2.append("".join(line_2))

out_path = script_dir / "deciphered_text.txt"


with out_path.open("w", encoding="utf-8") as file:
    file.write("=== Option 1 ===\n")
    file.writelines(f"{line}\n" for line in version_1)
    file.write("\n=== Option 2 ===\n")
    file.writelines(f"{line}\n" for line in version_2)

og_path = script_dir / "raw_text.txt"
og_lines = [line.rstrip("\r\n") for line in og_path.read_text(encoding="utf-8").splitlines()]

print(f"\nTotal lines — Original: {len(og_lines)}, Option 1: {len(version_1)}, Option 2: {len(version_2)}")

for line_num, (og, v1, v2) in enumerate(zip_longest(og_lines, version_1, version_2, fillvalue="<MISSING>"), start=1):
    if og == v1 and og == v2:
        print(f"Line {line_num}: 100% MATCH (both options)")
    elif og == v1:
        print(f"Line {line_num}: 100% MATCH (Option 1)")
    elif og == v2:
        print(f"Line {line_num}: 100% MATCH (Option 2)")
    else:
        print(f"Line {line_num}: PARTIAL / MISMATCH")
        print(f"  Original: {og}")
        print(f"  Option 1: {v1}")
        print(f"  Option 2: {v2}")