import argparse, json, sys
p = argparse.ArgumentParser()
p.add_argument("--ruid", required=True)
p.add_argument("--expected-commit", required=True)
p.add_argument("--expected-run-id", default="")
p.add_argument("--expected-repository", default="")
p.add_argument("--expected-workflow", default="")
p.add_argument("--manifest", required=True)
p.add_argument("--output", required=True)
a = p.parse_args()
with open(a.manifest) as f:
    m = json.load(f)
checks = []
def check(field, expected):
    if not expected:
        return
    if str(m.get(field, "")) != str(expected):
        print(f"{field} mismatch: {m.get(field)} vs {expected}")
        sys.exit(1)
    checks.append(field)
check("sha", a.expected_commit)
check("run_id", a.expected_run_id)
check("repository", a.expected_repository)
check("workflow", a.expected_workflow)
with open(a.output, "w") as f:
    json.dump({"status": "validated", "ruid_recorded": a.ruid,
               "manifest_ruid": m.get("ruid"), "sha": m.get("sha"),
               "run_id": m.get("run_id"), "checks_passed": checks}, f, indent=2)
print("validated OK checks=" + ",".join(checks))
