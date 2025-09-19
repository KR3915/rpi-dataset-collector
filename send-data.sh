#!/bin/bash

# Složka na RPi, kterou chceš kopírovat
LOCAL_DIR="/home/kr3915/dataset/dataset/"

# Cílový počítač a složka
REMOTE_USER="kr3915"
REMOTE_HOST="10.63.34.116"
REMOTE_DIR="/home/kr3915/dataset/"

# Vytvoří cílovou složku na PC, pokud ještě neexistuje
mkdir -p "${LOCAL_DIR}"
# Přenos složky přes rsync (včetně podadresářů a všech souborů)

scp -r "${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_DIR}" "${LOCAL_DIR}"
echo "hotovo"
