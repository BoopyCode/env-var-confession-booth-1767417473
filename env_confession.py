#!/usr/bin/env python3
"""
.env Confession Booth - Where your environment variables come to confess their sins.
"""

import os
import sys
from collections import defaultdict

def read_env_file(filepath='.env'):
    """Reads .env file, returns list of (key, value, line_num) tuples.
    Skips comments and empty lines like a good citizen."""
    confessions = []
    try:
        with open(filepath, 'r') as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' in line:
                    key, val = line.split('=', 1)
                    confessions.append((key.strip(), val.strip(), i))
    except FileNotFoundError:
        print(f"No .env file found. Your secrets are safe... for now.")
    return confessions

def analyze_confessions(confessions):
    """Analyzes sins: duplicates, empty values, and suspicious patterns."""
    sins = defaultdict(list)
    key_counts = defaultdict(int)
    
    for key, val, line in confessions:
        key_counts[key] += 1
        
        # Detect sins
        if key_counts[key] > 1:
            sins['duplicate'].append(f"Line {line}: '{key}' - Multiple personalities")
        if not val:
            sins['empty'].append(f"Line {line}: '{key}' - Empty promises")
        if 'password' in key.lower() and val == 'changeme':
            sins['suspicious'].append(f"Line {line}: '{key}' - Really? 'changeme'?")
    
    return sins

def main():
    """Main confession ritual."""
    print("\n=== .env CONFESSION BOOTH ===\n")
    print("Bless me, developer, for I have sinned...\n")
    
    confessions = read_env_file()
    if not confessions:
        return
    
    print(f"Found {len(confessions)} environment variables.")
    
    sins = analyze_confessions(confessions)
    
    if not sins:
        print("\nNo sins detected! You're a saint! (Or lying)")
        return
    
    # Confess sins
    for sin_type, messages in sins.items():
        print(f"\n--- {sin_type.upper()} SINS ---")
        for msg in messages:
            print(f"  {msg}")
    
    print(f"\nTotal sins: {sum(len(v) for v in sins.values())}")
    print("\nSay 3 Hail Marys and refactor your .env file.")

if __name__ == '__main__':
    main()