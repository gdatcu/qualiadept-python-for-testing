"""Session 10 – the examples from Chapter 6."""

# -------------------- Example 1 --------------------
import yaml   # pip install pyyaml

with open(".github/workflows/tests.yml", encoding="utf-8") as f:
    wf = yaml.safe_load(f)

triggers = wf.get("on", wf.get(True))   # the YAML 1.1 trap: the key "on" is read as True!
print(sorted(triggers))                 # → ['pull_request', 'push', 'schedule', 'workflow_dispatch']
print(list(wf["jobs"]))                 # → ['unit-api', 'ui', 'report']
print(wf["jobs"]["ui"]["needs"])        # → unit-api
print(wf["jobs"]["report"]["if"])       # → always()
