import hashlib
import os
import json
import sys
from datetime import datetime

LAB_DIR = "FIM_Lab_64"
BASELINE_FILE = "baseline_64.json"
REPORT_FILE = "report_64.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()
def scan_directory(directory):
    if not os.path.isdir(directory):
        raise FileNotFoundError("Izlenecek klasor bulunamadi.")

    file_hashes = {}

    def scan_error(error):
        raise error

    for root, dirs, files in os.walk(directory, onerror=scan_error):
        for filename in files:
            file_path = os.path.join(root, filename)
            relative_path = os.path.relpath(file_path, directory)

            file_hashes[relative_path] = calculate_hash(file_path)

    return file_hashes


def create_baseline():
    file_hashes = scan_directory(LAB_DIR)

    baseline = {
        "scan_time": datetime.now().isoformat(),
        "directory": LAB_DIR,
        "files": file_hashes
    }

    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)

    print("Baseline basariyla olusturuldu.")


def compare_files():
    with open(BASELINE_FILE, "r") as file:
        baseline = json.load(file)

    old_files = baseline["files"]
    current_files = scan_directory(LAB_DIR)

    findings = []

    for filename in old_files:
        if filename not in current_files:
            findings.append({
                "file": filename,
                "status": "DELETED",
                "severity": "High",
                "öneri": "Dosyanin silinme nedenini arastirin."
            })

        elif old_files[filename] != current_files[filename]:
            findings.append({
                "file": filename,
                "status": "MODIFIED",
                "severity": "High",
                "öneri": "Dosya degisikligini inceleyin."
            })

    for filename in current_files:
        if filename not in old_files:
            findings.append({
                "file": filename,
                "status": "ADDED",
                "severity": "Medium",
                "öneri": "Yeni dosyanin kaynagini dogrulayin."
            })

    return findings


def generate_report():
    findings = compare_files()

    report = {
        "scan_time": datetime.now().isoformat(),
        "directory": LAB_DIR,
        "total_findings": len(findings),
        "findings": findings
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("Rapor basariyla olusturuldu.")
    print("Toplam bulgu:", len(findings))


def main():
    try:
        if not os.path.exists(BASELINE_FILE):
            create_baseline()
        else:
            generate_report()

    except (OSError, ValueError, KeyError, TypeError) as error:
        print("Hata:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
