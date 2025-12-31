#!/bin/bash
# Script malveillant simulé Linux - Éducatif UNIQUEMENT

echo "[SIMULATION MALWARE] Analyse système..."
echo "Utilisateur: $(whoami)" >> /home/nassim/Bureau/MiniProjet3_SilentExecution/logs/bureau_scan.log
echo "Bureau: $(ls -la ~/Bureau/ 2>/dev/null || ls -la ~/Desktop/)" >> /home/nassim/Bureau/MiniProjet3_SilentExecution/logs/bureau_scan.log
echo "Documents: $(ls ~/Documents/ 2>/dev/null)" >> /home/nassim/Bureau/MiniProjet3_SilentExecution/logs/bureau_scan.log

# Simulation suppression (commentée)
# rm -rf /tmp/test_malware/*
mkdir -p /tmp/test_malware
echo "Fichiers critiques scannés" >> /home/nassim/Bureau/MiniProjet3_SilentExecution/logs/malicious.log

echo "[SIMULATION] Persistance activée - Vérifiez logs/"
sleep 2
