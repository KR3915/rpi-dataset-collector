#!/bin/bash

# Složka na RPi, kterou chceš kopírovat
SOURCE_DIR="/home/kr3915/dataset/dataset/"

# Cílový počítač a složka
REMOTE_USER="kr3915"
REMOTE_HOST="10.163.192.116"
REMOTE_DIR="/home/kr3915/dataset/"

# Vytvoří cílovou složku na PC, pokud ještě neexistuje

scp -r "${SOURCE_DIR}" "${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_DIR}"
# Přenos složky přes rsync (včetně podadresářů a všech souborů)

echo "✅ Složka byla synchronizována na $REMOTE_HOST:$REMOTE_DIR"
