# rev-ctf
**Feistel Shuffle CTF Challenge**

## Challenge Description
"They shuffled the deck, scribbled over cards, then locked the box. Can you reverse the performance and read what's inside?"

**Points:** 30  
**Flag Format:** KPMG_CTF{}

## Files
- `challenge.txt` - Contains the encrypted flag data (hex encoded)
- `solution.py` - Python script to decrypt and retrieve the flag
- `encrypt.py` - Script used to create the challenge (for reference)

## How to Solve

### Quick Start
Simply run the solution script:
```bash
python3 solution.py
```

The script will:
1. Read the encrypted data from `challenge.txt`
2. Apply Feistel cipher decryption
3. Display the flag

### Understanding the Challenge

This challenge uses a **Feistel cipher**, a symmetric structure commonly used in block ciphers like DES. The key characteristics are:

1. **Block Structure**: Data is split into two halves (left and right)
2. **Round Function**: A non-invertible function applied to one half
3. **XOR Operation**: The output is XORed with the other half
4. **Swap**: The two halves are swapped after each round

The beauty of Feistel ciphers is that decryption uses the same algorithm as encryption, just with the round keys applied in reverse order.

### Decryption Process

```python
# Key generation (same for encryption and decryption)
keys = [(i * 13 + 7) & 0xFF for i in range(8)]

# For each 2-byte block:
# 1. Apply round function in reverse order
# 2. XOR and swap operations
# 3. Reconstruct original data
```

## Educational Notes

- **Feistel Networks**: Named after Horst Feistel, these structures are fundamental to modern cryptography
- **Reversibility**: The Feistel structure ensures that encryption is reversible even if the round function is not
- **Security**: Real-world implementations use many more rounds and complex round functions

## Solution
Run `python3 solution.py` to get the flag!
