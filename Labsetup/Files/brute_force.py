try:
    from Crypto.Cipher import AES
except ImportError:
    from Cryptodome.Cipher import AES

from binascii import unhexlify

# Provided ciphertext (hex string from the lab)
ciphertext_hex = '764aa26b55a4da654df6b19e4bce00f4ed05e09346fb0e762583cb7da2ac93a2'
ciphertext = bytes.fromhex(ciphertext_hex)

# Provided IV
iv = bytes.fromhex('aabbccddeeff00998877665544332211')

# Known plaintext
known_plaintext = b'This is a top secret.'

# Function to pad the key to 16 bytes with '#'
def pad_key(word):
    return word.encode() + b'#' * (16 - len(word))

# Open the wordlist
with open('words.txt', 'r') as file:
    for line in file:
        word = line.strip()
        
        if len(word) > 16:
            continue  # Skip too-long words
        
        key = pad_key(word)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        
        decrypted = cipher.decrypt(ciphertext)

        # Remove padding (since we know the exact plaintext length)
        decrypted_message = decrypted[:len(known_plaintext)]

        if decrypted_message == known_plaintext:
            print(f'Found the key: {word}')
            break
    else:
        print('Key not found in the dictionary.')
