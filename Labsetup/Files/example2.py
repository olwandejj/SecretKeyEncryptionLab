def xor_bytes(a, b):
    return bytes([x ^ y for x, y in zip(a, b)])

# Bob's IV and Next IV
iv_bob = bytes.fromhex('6f5bb0915e9f66a3ffe1a5883c977e5d')
iv_next = bytes.fromhex('fc39cffd5e9f66a3ffe1a5883c977e5d')

# "Yes" + PKCS#7 padding
plaintext = b'Yes' + bytes([0x0d] * 13)

# Calculate crafted plaintext
step1 = xor_bytes(plaintext, iv_bob)
crafted_plaintext = xor_bytes(step1, iv_next)

print("Crafted plaintext to send to the oracle (in hex):")
print(crafted_plaintext.hex())