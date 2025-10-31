# Feistel Shuffle - Solution Walkthrough

## Understanding the Challenge

The challenge title "Feistel Shuffle" hints at using a **Feistel cipher**, which is a fundamental building block in cryptography. The description "shuffled the deck, scribbled over cards, then locked the box" metaphorically describes the encryption process.

## Step 1: Identify the Cipher

The name "Feistel Shuffle" directly tells us we're dealing with a Feistel cipher. This is a symmetric structure where:
- Data is divided into two halves
- A function is applied to one half
- The result is XORed with the other half
- The halves are swapped
- This process repeats for multiple rounds

## Step 2: Understand Feistel Properties

The key insight about Feistel ciphers is that **decryption uses the same algorithm as encryption**, just with round keys applied in reverse order. This makes them elegant and efficient.

## Step 3: Analyze the Encrypted Data

Looking at `challenge.txt`:
```
d8304f2a410031e5ee9413a82468ac7841002286bec9f087742fe04b94cf54687ea2
```

This is 34 bytes of hex-encoded data (68 hex characters ÷ 2).

## Step 4: Implement Decryption

The decryption process:

1. **Generate keys**: `keys = [(i * 13 + 7) & 0xFF for i in range(8)]`
   - This creates 8 round keys

2. **Process in blocks**: Split data into 2-byte blocks

3. **Apply Feistel rounds in reverse**:
   ```python
   for each round key (in reverse):
       new_right = left
       new_left = right XOR f(left, key)
       left, right = new_left, new_right
   ```

4. **Concatenate results**: Combine all decrypted blocks

## Step 5: Run the Solution

Simply execute:
```bash
python3 solution.py
```

This will output:
```
FLAG FOUND: KPMG_CTF{F3ist3l_C1ph3r_R3v3rs3d}
```

## Key Learning Points

1. **Feistel Structure**: Understanding how Feistel ciphers work is crucial for cryptography
2. **Reversibility**: Feistel ciphers can be decrypted even if the round function is one-way
3. **Block Ciphers**: Real-world ciphers like DES use Feistel structures
4. **Key Scheduling**: The order of key application matters for security

## Flag

```
KPMG_CTF{F3ist3l_C1ph3r_R3v3rs3d}
```
