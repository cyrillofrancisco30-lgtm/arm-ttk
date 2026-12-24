import os, sys
from cryptography.hazmat.primitives import serialization
key = serialization.load_pem_private_key(os.environ["XA_SIGNING_KEY"].encode(), password=None)
targets = [("evidence/manifest.json", "evidence/manifest.sig"),
           ("xa-trust-verifier/evidence_aep.json", "evidence/evidence_aep.sig")]
for src, dst in targets:
    data = open(src, "rb").read()
    msg = b"XA-TRUST-EVIDENCE-v1\n" + os.path.basename(src).encode() + b"\n" + data
    open(dst, "w").write(key.sign(msg).hex() + "\n")
    print("signed", src, "->", dst)
