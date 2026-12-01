#!/usr/bin/env bash
# Import every stored workflow into a throwaway n8n home to prove it loads.
# Usage: N8N_BIN=/path/to/n8n tools/import_check.sh   (n8n 2.x needs Node 24)
set -euo pipefail
home=$(mktemp -d); mkdir "$home/wf"; i=0
while IFS= read -r f; do
  i=$((i+1))
  python3 -c "import json,sys; w=json.load(open(sys.argv[1])); w['id']='sea%012d'%int(sys.argv[2]); json.dump(w, open(sys.argv[3],'w'))" "$f" "$i" "$home/wf/$(printf %04d $i).json"
done < <(find functions -name workflow.json | sort)
N8N_USER_FOLDER="$home" N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=false N8N_DIAGNOSTICS_ENABLED=false "$N8N_BIN" import:workflow --separate --input="$home/wf" 2>&1 | grep -E "Importing|Successfully|error|Cannot"
