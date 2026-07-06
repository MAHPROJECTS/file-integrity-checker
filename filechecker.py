# IMPORTS
# Python hashnig library
import hashlib
# GUI
from tkinter import Tk
from tkinter.filedialog import askopenfilename
# JSON and file handling
import json
import os

# LOAD SAVED HASHES

if os.path.exists("hashes.json"):
    with open("hashes.json", "r") as file:
        saved_hashes = json.load(file)
else:
    saved_hashes = {}



# CREATE WINDOW

root = Tk()
root.withdraw()



# OPEN FILE PICKER

file_path = askopenfilename()


# READ SELECTED FILE


with open(file_path, "rb") as file:
    data = file.read()


# CALCULATE HASHES


sha256_hash = hashlib.sha256(data).hexdigest()
md5_hash = hashlib.md5(data).hexdigest()


# GET FILE NAME

filename = os.path.basename(file_path)


# CHECK IF FILE ALREADY EXISTS

if filename in saved_hashes:

    old_hash = saved_hashes[filename]["sha256"]

    if old_hash == sha256_hash:
        print("✅ File unchanged")
    else:
        print("❌ File has been modified")

else:

    saved_hashes[filename] = {
        "sha256": sha256_hash,
        "md5": md5_hash
    }

    print("📌 File hash saved for future checks")



# SAVE UPDATED HASHES

with open("hashes.json", "w") as file:
    json.dump(saved_hashes, file, indent=4)


print("\nSHA-256:")
print(sha256_hash)