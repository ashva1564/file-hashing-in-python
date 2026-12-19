import os
import hashlib
import time



folder = r"C:\Users\Lenovo\OneDrive\Desktop\c_coding\c_code\cybersecurity_skillme\test_file"
def hash_file(path):
    sha = hashlib.sha256()
    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha.update(chunk)
    return sha.hexdigest()

def get_hashes():
    hashes = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            hashes[filename] = hash_file(path)

    return hashes
original_hashes = get_hashes()

print("File monitoring started")

while True:
    time.sleep(5)

    current_hashes = get_hashes()

    for filename in current_hashes:
        if filename not in original_hashes:
            print(filename, "- NEW FILE")

        elif current_hashes[filename] != original_hashes[filename]:
            print(filename, "- MODIFIED")

    for filename in original_hashes:
        if filename not in current_hashes:
            print(filename, "- DELETED")
    original_hashes = current_hashes