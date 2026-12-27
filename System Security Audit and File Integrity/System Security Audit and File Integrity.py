import hashlib
from pathlib import Path

file_path = Path("System Security Audit and File Integrity//finmark_workstation_config_modified.txt")
original_copy_path = Path("System Security Audit and File Integrity//finmark_workstation_config_baseline.txt")
hash_baseline_path = Path("System Security Audit and File Integrity//finmark_workstation_config_baseline.sha256")

def sha256_of(path):
    """Return the SHA-256 hex digest of a file, read in binary mode."""
    return hashlib.sha256(path.read_bytes()).hexdigest()

print("=== FILE INTEGRITY CHECK ===")

if not file_path.is_file():
    print("Result: FAIL - File Missing")

else:
    current_hash = sha256_of(file_path)

    if not hash_baseline_path.is_file():
        source = original_copy_path if original_copy_path.is_file() else file_path
        baseline_hash = sha256_of(source)
        hash_baseline_path.write_text(baseline_hash + "\n")
        print("Baseline Created Successfully")
        print("Baseline Source:", source.name)
        print("Baseline Hash:", baseline_hash)
        print("Current Hash:", current_hash)

    else:
        baseline_hash = hash_baseline_path.read_text().strip()
        print("Baseline Hash:", baseline_hash)
        print("Current Hash:", current_hash)

        if current_hash == baseline_hash:
            print("Result: PASS - No Change Detected")
        else:
            print("Result: FAIL - File Modified")