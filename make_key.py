from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

private_key = Ed25519PrivateKey.generate()

# "x" means: create the file, but never overwrite an existing one
with open("researcher.key", "x") as file:
    file.write(private_key.private_bytes_raw().hex())

print("Public key:", private_key.public_key().public_bytes_raw().hex())