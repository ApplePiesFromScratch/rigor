#!/bin/sh
# check.sh: the instruments against their planted faults, the Lean auditor's gate, and the word lint over the docs.
set -e
export PATH="$HOME/.elan/bin:$PATH"
python3 tests/run.py
python3 tools/casecheck.py
python3 tools/wordlint.py README.md docs/*.md
python3 tools/idlint.py
python3 tools/revise.py tools/revisions/idlint_v1.py tools/revisions/idlint_v2.py
python3 tools/revise.py tools/revisions/idlint_v2.py tools/idlint.py
python3 tools/revise.py --plant
python3 paradox/check.py
python3 matrix/run.py
python3 tools/idlint.py --plant
printf 'The sweep is known else''where as backpropagation.\n' > /tmp/_id_plant.md
if python3 tools/idlint.py /tmp/_id_plant.md > /dev/null; then echo "idlint: PLANT MISSED"; exit 1; else echo "idlint: planted file caught"; fi
(cd auditor && lake build > /dev/null && lake env lean Audit.lean 2>&1 | grep -o "AUDIT.*" | sed 's/AUDIT //' > audit.txt && python3 gate.py)
(cd forge && python3 tests/run.py | tail -1 | grep -q "META-GATE PASSED")
echo "forge: META-GATE PASSED"
(cd pl_verify && if python3 tests/run.py > /tmp/plverify_out.txt 2>&1; then :; fi; tail -6 /tmp/plverify_out.txt; tail -1 /tmp/plverify_out.txt | grep -q "BUILD PASSED")
echo "pl_verify: BUILD PASSED"
python3 tools/shlint.py
python3 tools/projlint.py tools/cuts.txt README.md docs/*.md
python3 tools/projlint.py --plant
python3 tools/shlint.py --plant
echo "check.sh: all green"
