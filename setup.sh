#!/bin/bash

# Wawona Repository Setup Script
# Jailbroken iOS only (Sileo / NewTerm). Not Termux. Not App Store.

set -e

echo "[*] Wawona Repository Setup"
echo "[!] APT for Sileo on jailbroken iOS (rootless/rootful). Mode B Wawona, tweaks, and native Wayland clients."
echo "[!] Not Termux. Not App Store / Play. Store Wawona never runs this script."

OS_TYPE=$(uname -o 2>/dev/null || echo "Unknown")
if [ "$OS_TYPE" = "Android" ]; then
    echo "[!] Termux / Android is not supported on this repo."
    echo "[!] Use a jailbroken iPhone or iPad with Sileo (or another APT client)."
    exit 1
fi

REPO_URL="https://repo.wawona.io"
echo "[+] Detected iOS/Darwin"
if [ -d "/var/jb/etc/apt" ]; then
    SOURCE_FILE="/var/jb/etc/apt/sources.list.d/wawona.list"
else
    SOURCE_FILE="/etc/apt/sources.list.d/wawona.list"
fi

echo "[+] Adding source: $REPO_URL"
echo "[+] Target file: $SOURCE_FILE"

LINE="deb [trusted=yes] $REPO_URL ./"

DIR=$(dirname "$SOURCE_FILE")
if [ "$(id -u)" -ne 0 ]; then
    sudo mkdir -p "$DIR"
    echo "$LINE" | sudo tee "$SOURCE_FILE" > /dev/null
else
    mkdir -p "$DIR"
    echo "$LINE" > "$SOURCE_FILE"
fi
echo "[+] Repository updated in $SOURCE_FILE"

echo "[+] Repository added successfully!"
echo "[*] Running apt update..."

if [ "$(id -u)" -ne 0 ]; then
    sudo apt update
else
    apt update
fi

echo "[!] Done! Install with 'apt install <pkg>' or search in Sileo."
