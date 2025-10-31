#!/usr/bin/env python3
"""
Feistel Shuffle - CTF Challenge Solution
=========================================

This script implements a Feistel cipher decryption to solve the challenge.
The Feistel cipher is a symmetric structure used in many block ciphers.

The challenge involves:
1. Reading encrypted data
2. Reversing the Feistel cipher rounds
3. Extracting the flag in format KPMG_CTF{}
"""

def feistel_round_function(half_block, round_key):
    """
    Simple round function for Feistel cipher.
    XOR with round key and apply simple transformation.
    """
    result = half_block ^ round_key
    # Simple substitution
    result = (result * 7) & 0xFF
    return result

def feistel_decrypt_block(left, right, keys):
    """
    Decrypt a block using Feistel cipher structure.
    For Feistel cipher, decryption uses the same structure as encryption
    but with keys applied in reverse order.
    """
    # Apply rounds in reverse for decryption
    for i in range(len(keys) - 1, -1, -1):
        # Reverse of encryption:
        # Since encryption did: new_right = old_left XOR f(old_right, key)
        #                      new_left = old_right
        # Decryption: old_right = new_left
        #            old_left = new_right XOR f(new_left, key)
        new_right = left
        new_left = right ^ feistel_round_function(left, keys[i])
        left, right = new_left, new_right
    
    return left, right

def decrypt_feistel(encrypted_data, num_rounds=8):
    """
    Decrypt data using Feistel cipher with given number of rounds.
    """
    # Generate round keys (same as encryption)
    keys = [(i * 13 + 7) & 0xFF for i in range(num_rounds)]
    
    decrypted = []
    
    # Process data in pairs (blocks of 2 bytes)
    for i in range(0, len(encrypted_data), 2):
        if i + 1 < len(encrypted_data):
            left = encrypted_data[i]
            right = encrypted_data[i + 1]
            
            # Decrypt the block
            dec_left, dec_right = feistel_decrypt_block(left, right, keys)
            
            decrypted.append(dec_left)
            decrypted.append(dec_right)
        else:
            # Odd byte at the end
            decrypted.append(encrypted_data[i])
    
    return bytes(decrypted)

def main():
    # Read the challenge file
    with open('challenge.txt', 'r') as f:
        content = f.read().strip()
    
    # The content is hex encoded encrypted data
    try:
        encrypted_bytes = bytes.fromhex(content)
    except ValueError:
        print("Error: Invalid hex data in challenge.txt")
        return
    
    print(f"Encrypted data (hex): {encrypted_bytes.hex()}")
    print(f"Encrypted data length: {len(encrypted_bytes)} bytes")
    print()
    
    # Decrypt using Feistel cipher with 8 rounds
    print("Decrypting with Feistel cipher (8 rounds)...")
    decrypted = decrypt_feistel(encrypted_bytes, num_rounds=8)
    
    # Remove null padding if present
    decrypted = decrypted.rstrip(b'\x00')
    
    try:
        flag = decrypted.decode('ascii')
        print(f"\n{'='*60}")
        print(f"FLAG FOUND: {flag}")
        print(f"{'='*60}")
        
        # Verify it's in the correct format
        if flag.startswith('KPMG_CTF{') and flag.endswith('}'):
            print("\n✓ Flag format is correct!")
        else:
            print("\n⚠ Warning: Flag might not be in the expected format")
            
    except UnicodeDecodeError:
        print("Error: Decrypted data is not valid ASCII")
        print(f"Decrypted bytes: {decrypted.hex()}")

if __name__ == '__main__':
    main()
