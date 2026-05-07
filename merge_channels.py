#!/usr/bin/env python3
import urllib.request
import os

# Download the iptv-org list
print("Downloading iptv-org channels...")
iptv_org_url = "https://iptv-org.github.io/iptv/index.m3u"
try:
    with urllib.request.urlopen(iptv_org_url) as response:
        iptv_org_content = response.read().decode('utf-8', errors='ignore')
except Exception as e:
    print(f"Error downloading from iptv-org: {e}")
    iptv_org_content = ""

# Read existing channels
print("Reading existing channels...")
try:
    with open('channels.m3u', 'r', encoding='utf-8', errors='ignore') as f:
        existing_content = f.read()
except:
    existing_content = ""

# Merge both lists
print("Merging lists...")
merged = "#EXTM3U\n"

# Add existing channels first
if existing_content:
    lines = existing_content.strip().split('\n')
    # Skip the #EXTM3U header if present
    for line in lines:
        if line.strip() and line != "#EXTM3U":
            merged += line + "\n"

# Add iptv-org channels
if iptv_org_content:
    lines = iptv_org_content.strip().split('\n')
    # Skip the #EXTM3U header if present
    for line in lines:
        if line.strip() and line != "#EXTM3U":
            merged += line + "\n"

# Save merged file
print("Saving merged file...")
with open('channels.m3u', 'w', encoding='utf-8') as f:
    f.write(merged)

print("Done! Merged channels saved to channels.m3u")
