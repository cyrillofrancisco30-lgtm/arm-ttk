import sys
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
base = Path("./xa-evidence/evidence")
pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(Path("keys/ci_ed25519.pub").read_text().strip()))
ok = True
for arq, src, sigf in [("manifest.json", base/"evidence/manifest.json", base/"evidence/manifest.sig"), ("evidence_aep.json", base/"xa-trust-verifier/evidence_aep.json", base/"evidence/evidence_aep.sig")]:
    try:
        pub.verify(bytes.fromhex(sigf.read_text().strip()), b"XA-TRUST-EVIDENCE-v1\n" + arq.encode() + b"\n" + src.read_bytes())
        print(arq, "VALIDA")
    except (InvalidSignature, FileNotFoundError, ValueError):
        print(arq, "REJEITADA")
        ok = False
sys.exit(0 if ok else 1)
