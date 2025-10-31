# Hints for Feistel Shuffle

Need some help? Here are progressive hints:

## Hint 1: The Name
The challenge name "Feistel Shuffle" is your biggest clue. Research what a Feistel cipher is.

## Hint 2: The Structure  
Feistel ciphers work by:
- Splitting data into two halves
- Applying a function to one half
- XORing the result with the other half
- Swapping the halves
- Repeating for multiple rounds

## Hint 3: Reversibility
The beauty of Feistel ciphers is that you can decrypt them using the **same algorithm** as encryption, just with the round keys in **reverse order**.

## Hint 4: The Round Function
The round function in this challenge is simple:
```python
f(half, key) = ((half XOR key) * 7) mod 256
```

## Hint 5: Key Generation
The round keys are generated with a simple formula:
```python
keys = [(i * 13 + 7) & 0xFF for i in range(8)]
```

## Hint 6: Implementation
You need to:
1. Read the hex-encoded data from challenge.txt
2. Process it in 2-byte blocks
3. Apply the Feistel decryption for 8 rounds
4. Convert the result back to ASCII

## Still Stuck?
Check out the `solution.py` file for the complete implementation!
