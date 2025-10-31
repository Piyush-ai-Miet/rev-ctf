#!/usr/bin/env python3
"""
Feistel Shuffle - Challenge Creation Script
============================================

This script creates the encrypted challenge data using a Feistel cipher.
The flag is encrypted with 8 rounds of Feistel encryption.
"""

def feistel_round_function(half_block, round_key):
    """
    Simple round function for Feistel cipher.
    XOR with round key and apply simple transformation.
    """
    result = half_block ^ round_key
    # Simple substitution (multiply by 7 mod 256)
    result = (result * 7) & 0xFF
    return result

def feistel_encrypt_block(left, right, keys):
    """
    Encrypt a block using Feistel cipher structure.
    """
    for key in keys:
        # Standard Feistel structure:
        # new_left = right
        # new_right = left XOR f(right, key)
        new_left = right
        new_right = left ^ feistel_round_function(right, key)
        left, right = new_left, new_right
    
    return left, right

def feistel_encrypt(data, num_rounds=8):
    """
    Encrypt data using Feistel cipher with given number of rounds.
    """
    # Generate round keys
    keys = [(i * 13 + 7) & 0xFF for i in range(num_rounds)]
    
    # Pad data to even length
    if len(data) % 2 == 1:
        data = data + b'\x00'
    
    encrypted = []
    
    # Process data in pairs (blocks of 2 bytes)
    for i in range(0, len(data), 2):
        left = data[i]
        right = data[i + 1]
        
        # Encrypt the block
        enc_left, enc_right = feistel_encrypt_block(left, right, keys)
        
        encrypted.append(enc_left)
        encrypted.append(enc_right)
    
    return bytes(encrypted)

def main():
    # The flag to encrypt
    flag = b"KPMG_CTF{F3ist3l_C1ph3r_R3v3rs3d}"
    
    print(f"Original flag: {flag.decode()}")
    print(f"Flag length: {len(flag)} bytes")
    print()
    
    # Encrypt using Feistel cipher with 8 rounds
    encrypted = feistel_encrypt(flag, num_rounds=8)
    
    print(f"Encrypted (hex): {encrypted.hex()}")
    print(f"Encrypted length: {len(encrypted)} bytes")
    print()
    
    # Save to challenge file
    with open('challenge.txt', 'w') as f:
        f.write(encrypted.hex())
    
    print("✓ Challenge data saved to challenge.txt")
    print()
    print("Challenge created successfully!")
    print("Players should decrypt this to retrieve the flag.")

if __name__ == '__main__':
    main()
