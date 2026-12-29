import secrets

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# The real agent's keys
researcher_private = Ed25519PrivateKey.generate()
researcher_public = researcher_private.public_key()  # the hub keeps this

# An impostor has its own, different key
impostor_private = Ed25519PrivateKey.generate()

# The hub sends a random challenge
challenge = secrets.token_bytes(32)


def verify(signature):
    try:
        researcher_public.verify(signature, challenge)
        return "Accepted"
    except InvalidSignature:
        return "Rejected"


print("Real Researcher:", verify(researcher_private.sign(challenge)))
print("Impostor:", verify(impostor_private.sign(challenge)))