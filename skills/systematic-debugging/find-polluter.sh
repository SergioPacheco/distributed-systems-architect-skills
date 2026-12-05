#!/usr/bin/env bash
# Scan tests for an unwanted file/directory. Run only in an authorized disposable workspace.
# Usage: bash find-polluter.sh <file_or_dir_to_check> <test_pattern>
# Exit 0: every selected test ran successfully and no pollution was observed.
# Exit 1: pollution was observed. Exit 2: invalid/inconclusive execution.
set -u
if [ "$#" -ne 2 ]; then
  echo "Usage: $0 <file_or_dir_to_check> <test_pattern>" >&2
  exit 2
fi
POLLUTION_CHECK="$1"
TEST_PATTERN="${2#./}"
if [ -e "$POLLUTION_CHECK" ]; then
  echo "Inconclusive: pollution already exists before the scan: $POLLUTION_CHECK" >&2
  exit 2
fi
if ! command -v npm >/dev/null 2>&1; then
  echo "Inconclusive: npm is unavailable; no tests executed" >&2
  exit 2
fi
mapfile -t TEST_FILES < <(find . -type f \( -path "./$TEST_PATTERN" -o -path "./${TEST_PATTERN//\*\*\//}" \) | sort -u)
if [ "${#TEST_FILES[@]}" -eq 0 ]; then
  echo "Inconclusive: no matching test files; no tests executed" >&2
  exit 2
fi
for TEST_FILE in "${TEST_FILES[@]}"; do
  echo "Running: $TEST_FILE"
  status=0
  npm test -- "$TEST_FILE" || status=$?
  if [ -e "$POLLUTION_CHECK" ]; then
    echo "Pollution observed after: $TEST_FILE"
    exit 1
  fi
  if [ "$status" -ne 0 ]; then
    echo "Inconclusive: test command failed ($status); cannot claim a clean scan" >&2
    exit 2
  fi
done
echo "No pollution observed in ${#TEST_FILES[@]} successfully executed test(s)."
exit 0
