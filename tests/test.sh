#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

set +e
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA 2>&1 | tee /tmp/pytest.out
RESULT=${PIPESTATUS[0]}
set -e

cp /tmp/pytest.out /logs/verifier/test-stdout.txt || true

if [ "$RESULT" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit "$RESULT"
