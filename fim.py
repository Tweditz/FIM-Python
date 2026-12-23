import hashlib
import os
import json
import sys
from datetime import datetime

LAB_DIR = "FIM_Lab_64"
BASELINE_FILE = "baseline_64.json"
SCRIPT_NAME = os.path.splitext(os.path.basename(__file__))[0]
REPORT_FILE = "report_64.json" if SCRIPT_NAME == "fim" else SCRIPT_NAME + "_cikti.json"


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
                "öneri": "Dosyanın silinme nedenini araştırın."
            })

        elif old_files[filename] != current_files[filename]:
            findings.append({
                "file": filename,
                "status": "MODIFIED",
                "severity": "High",
                "öneri": "Dosya değişikliğini inceleyin."
            })

    for filename in current_files:
        if filename not in old_files:
            findings.append({
                "file": filename,
                "status": "ADDED",
                "severity": "Medium",
                "öneri": "Yeni dosyanın kaynağını doğrulayın."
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

    labels = {"DELETED": "Silindi", "MODIFIED": "Değiştirildi", "ADDED": "Eklendi"}
    print("Referans kaydına göre değişiklikler")
    if not findings:
        print("Değişiklik tespit edilmedi.")
    for item in findings:
        status = item["status"]
        print(f"[{status}] {item['file']} - {labels[status]} ({item['severity']})")
        print("  Öneri:", item["öneri"])
    print("Rapor:", REPORT_FILE)
    print("Toplam bulgu:", len(findings))


def create_demo_lab():
    os.makedirs(LAB_DIR)

    demo_files = {
        "config_64.txt": "Konfigurasyon ID: 64\n",
        "logs_64.txt": "Sistem kayit numarasi: 64\n",
        "test_64.txt": "Butunluk test numarasi: 64\n"
    }

    for filename, content in demo_files.items():
        file_path = os.path.join(LAB_DIR, filename)

        with open(file_path, "x", encoding="utf-8") as file:
            file.write(content)

    print("Ornek laboratuvar ortami olusturuldu.")


def main():
    try:
        os.chdir(os.path.dirname(os.path.abspath(__file__)))

        if not os.path.exists(BASELINE_FILE):
            if not os.path.exists(LAB_DIR):
                create_demo_lab()

            create_baseline()
            print("Degisiklikleri tespit etmek icin dosyalari degistirip tekrar calistirin.")
        else:
            generate_report()

    except (OSError, ValueError, KeyError, TypeError) as error:
        print("Hata:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
