#!/bin/sh
# Process reviewer results one batch at a time: sh tools/audit/enqueue.sh BATCH... (log: cache/audit/queue.log)
# A failed batch discards uncommitted changes under data/ and views/, so commit your own edits first.
cd "$(dirname "$0")/../.."
exec flock cache/audit/queue.lock sh -c '
for b in "$@"; do
  if [ -f "cache/audit/reports/$b.msg" ] && git log --oneline | grep -q "Audit $b:"; then continue; fi
  sh tools/audit/process.sh "$b" || { echo "FAILED $b"; git reset -q HEAD -- data views; git checkout -q -- data views; }
  head -1 "cache/audit/reports/$b.apply.txt"
done
echo queue-done' sh "$@" >> cache/audit/queue.log 2>&1
