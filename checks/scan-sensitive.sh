#!/usr/bin/env bash
# Run before every commit:  checks/scan-sensitive.sh
# Looks through every file that would be committed for things that must not be public.
# Exits 1 and lists the hits if it finds any. Fix them, or, if a hit is fine to publish,
# add an exact line to checks/allowed.txt and say why in the commit message.
set -u
cd "$(git rev-parse --show-toplevel)"
allow=checks/allowed.txt
files=$(git ls-files -co --exclude-standard | grep -vxE "checks/(scan-sensitive.sh|allowed.txt)")
fail=0
hit() { echo "$1"; fail=1; }

# 1. Files that should never be here
for f in $files; do
  case "$f" in
    .env*|*.pem|*.key|*id_rsa*|*.p12|*credentials*|*MEMORY.md|.task-notes/*|*working-notes*|*transcript*|*.pyc|*__pycache__*)
      hit "file not allowed: $f";;
  esac
  [ -f "$f" ] && [ "$(wc -c <"$f")" -gt 10000000 ] && hit "file over 10 MB: $f"
done

# 2. Patterns inside files
pat='[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'                 # email addresses
pat="$pat|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"   # GitHub tokens
pat="$pat|sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]+"              # API keys
pat="$pat|AKIA[0-9A-Z]{16}|xox[abprs]-[A-Za-z0-9-]+|AIza[0-9A-Za-z_-]{30,}"
pat="$pat|-----BEGIN [A-Z ]*PRIVATE KEY-----"
pat="$pat|(password|passwd|secret|api[_-]?key|auth[_-]?token|bearer)[\"' ]*[:=]"
pat="$pat|/mnt/project-files|/mnt/user-data|/home/claude|/root/\.claude"   # workspace paths
pat="$pat|cmsg_[0-9A-Za-z]{10,}|cse_[0-9A-Za-z]{10,}|session_[0-9A-Za-z]{10,}|chan_[0-9A-Za-z]{10,}"  # chat and session ids
pat="$pat|\bxy\b|brendan|gmail\.com|\buser said\b|\bthe user\b"       # notes about the owner
out=$(grep -nIEio "$pat" $files 2>/dev/null | sort -u)
if [ -n "$out" ]; then
  # allowed.txt lines are "file:text", e.g. index.html:Brendan (line numbers are ignored)
  if [ -f "$allow" ]; then
    out=$(printf '%s\n' "$out" | awk -F: 'NR==FNR{if($0!~/^#/&&NF)a[tolower($0)]=1;next}{k=tolower($1":"substr($0,length($1)+length($2)+3)); if(!(k in a))print}' "$allow" -)
  fi
  [ -n "$out" ] && { echo "$out" | sed 's/^/found: /'; fail=1; }
fi

[ $fail = 0 ] && echo "scan-sensitive: clean ($(echo "$files" | wc -l) files)" || echo "scan-sensitive: FIX THE ABOVE BEFORE COMMITTING"
exit $fail
