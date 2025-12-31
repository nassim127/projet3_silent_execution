#!/usr/bin/env python3
import os
import subprocess
import datetime

BASE_DIR = "/home/nassim/Bureau/MiniProjet3_SilentExecution"

def log_status(message):
    print(f"[ANALYSEUR] {message}")
    os.makedirs(f"{BASE_DIR}/logs", exist_ok=True)
    with open(f"{BASE_DIR}/logs/analyzer.log", "a") as f:
        f.write(f"[{datetime.datetime.now()}] {message}\n")

def scan_autostart():
    log_status("=== SCAN AUTOSTART LINUX ===")
    autostart = os.path.expanduser("~/.config/autostart")
    if os.path.exists(autostart):
        for file in os.listdir(autostart):
            log_status(f"Suspect autostart: {file}")
            if "calculator" in file.lower() or "system" in file.lower():
                log_status(f"🚨 MALWARE DÉTECTÉ: {file}")
    else:
        log_status("Autostart vide")

def scan_cron():
    log_status("=== SCAN CRON JOBS ===")
    try:
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        if result.stdout:
            log_status("Cron jobs trouvés:")
            print(result.stdout)
            if "@reboot" in result.stdout or "python3" in result.stdout:
                log_status("🚨 CRON MALVEILLANT DÉTECTÉ!")
        else:
            log_status("Aucun cron job")
    except:
        log_status("Erreur lecture crontab")

def scan_propagation():
    log_status("=== SCAN PROPAGATION ===")
    targets = [os.path.expanduser("~/Bureau"), os.path.expanduser("~/Documents")]
    for target in targets:
        if os.path.exists(target) and os.path.isdir(target):
            for file in os.listdir(target):
                if "system_update.py" in file or "update.py" in file:
                    log_status(f"🚨 PROPAGATION: {os.path.join(target, file)}")
        else:
            log_status(f"Dossier absent: {target}")

def scan_ransomware():
    log_status("=== SCAN RANSOMWARE ===")
    test_dir = f"{BASE_DIR}/test_files"
    if os.path.exists(test_dir):
        locked_files = [f for f in os.listdir(test_dir) if f.endswith(".locked")]
        if locked_files:
            log_status(f"🚨 {len(locked_files)} fichiers verrouillés: {locked_files}")
        else:
            log_status("Aucun fichier verrouillé")

def scan_logs():
    log_status("=== DERNIÈRES ACTIONS MALWARE ===")
    log_file = f"{BASE_DIR}/logs/malware_sim.log"
    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            lines = f.readlines()[-5:]
            for line in lines:
                print(f"  {line.strip()}")

def main():
    os.makedirs(f"{BASE_DIR}/logs", exist_ok=True)
    log_status("=== ANALYSEUR MALWARE LINUX DÉMARRÉ ===")
    scan_autostart()
    scan_cron()
    scan_propagation()
    scan_ransomware()
    scan_logs()
    log_status("=== ANALYSE TERMINÉE ===")
    print(f"\n📋 Tous logs: {BASE_DIR}/logs/")
    print("🎯 Projet P3-C1 validé!")

if __name__ == "__main__":
    main()
