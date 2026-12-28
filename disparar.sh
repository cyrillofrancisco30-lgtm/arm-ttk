#!/usr/bin/env bash
set -euo pipefail
REPO="cyrillofrancisco30-lgtm/arm-ttk"
WF="423561267"
RUID="${1:?Uso: ./disparar.sh XA-ED25519-CI-004}"

echo "1/4 Disparando $RUID ..."
RESP="$(gh api -X POST "repos/$REPO/actions/workflows/$WF/dispatches" -f ref=master -F return_run_details=true -f "inputs[ruid]=$RUID")"
RUN_ID="$(printf '%s' "$RESP" | python3 -c 'import sys,json; print(json.load(sys.stdin)["workflow_run_id"])')"
echo "    workflow_run_id exato: $RUN_ID"
echo "    https://github.com/$REPO/actions/runs/$RUN_ID"

echo "2/4 Esperando a run $RUN_ID terminar ..."
gh run watch "$RUN_ID" --repo "$REPO" --exit-status

echo "3/4 Baixando a evidencia dessa run ..."
rm -rf xa-evidence
gh run download "$RUN_ID" --repo "$REPO" -D ./xa-evidence

echo "4/4 Conferindo assinatura e identidade ..."
python3 verify.py
RUID="$RUID" RUN_ID="$RUN_ID" python3 - <<'EOF'
import json, os, sys
m = json.load(open("xa-evidence/evidence/evidence/manifest.json"))
print("ruid:", m.get("ruid"), "| run_id:", m.get("run_id"))
if m.get("ruid") != os.environ["RUID"] or str(m.get("run_id")) != os.environ["RUN_ID"]:
    print("IDENTIDADE NAO BATE: esperado", os.environ["RUID"], os.environ["RUN_ID"])
    sys.exit(1)
print("identidade confere")
EOF
echo "OK: dispatch, execucao, assinatura e identidade amarrados na run $RUN_ID"
