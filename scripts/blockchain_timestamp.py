import os
import subprocess
import hashlib
import base64
from datetime import datetime

# --- CONFIG ---
script_path = os.path.abspath(__file__)
project_root = os.path.dirname(os.path.dirname(script_path))  # AESFR-BioDevOps root
pdf_file = os.path.join(project_root, "main.pdf")
ots_file = pdf_file + ".ots"
readme_file = os.path.join(project_root, "README.md")

# --- CHECK PDF EXISTS ---
if not os.path.isfile(pdf_file):
    print(f"Error: '{pdf_file}' not found!")
    exit(1)

# --- CREATE TIMESTAMP (safe re-run) ---
if os.path.isfile(ots_file):
    print(f"Timestamp already exists: '{ots_file}'")
    overwrite = input("Do you want to overwrite the existing timestamp? (y/n): ").lower()
    if overwrite != "y":
        print("Using existing timestamp file.")
    else:
        print(f"Overwriting '{ots_file}' …")
        os.remove(ots_file)
        try:
            subprocess.run(["ots", "stamp", pdf_file], check=True)
            print(f"Timestamp overwritten successfully: '{ots_file}'")
        except subprocess.CalledProcessError:
            print("Error: Failed to create timestamp.")
            exit(1)
else:
    print(f"Creating blockchain timestamp for '{pdf_file}' ...")
    try:
        subprocess.run(["ots", "stamp", pdf_file], check=True)
        print(f"Timestamp created successfully: '{ots_file}'")
    except subprocess.CalledProcessError:
        print("Error: Failed to create timestamp.")
        exit(1)

# --- GET TIMESTAMP DATE ---
timestamp_date = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

# --- READ OTS FILE AND ENCODE ---
with open(ots_file, "rb") as f:
    ots_content = f.read()

# Full Base64 encoding (for complete proof)
encoded_ots = base64.b64encode(ots_content).decode("utf-8")

# SHA256 hash of OTS (shorter proof for quick reference)
sha256_hash = hashlib.sha256(ots_content).hexdigest()

# --- CREATE DETAILED PROOF TEXT ---
proof_text = f"""
<!-- TIMESTAMP PROOF START -->
## 🔗 Blockchain Timestamp Proof

This project has been cryptographically time-stamped to prove authenticity and existence.

**Project file:** {os.path.basename(pdf_file)}  
**Timestamp date (UTC):** {timestamp_date}  

**SHA256 hash of OTS file:** {sha256_hash}  

**Base64-encoded OTS file:**  
```
{encoded_ots}```
<!-- TIMESTAMP PROOF END -->
"""