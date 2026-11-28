#!/usr/bin/env bash
# One-off: download the 1-minute data for the momentum study and push it to the
# "research-data" branch. Read-only on Upstox. Touches only ~/nifty-research-data.
# Does not stop, restart or read anything of the EMA bot.
#
# Run from anywhere, ideally inside tmux or with nohup so an SSH drop does not stop it:
#   nohup bash ~/nifty-forecast/research/run_fetch.sh > ~/research_fetch.log 2>&1 &
#   tail -f ~/research_fetch.log
# Quick test first (one stock, one month):
#   bash ~/nifty-forecast/research/run_fetch.sh --only TCS --from 2026-10-01
set -u
CODE="${NF_CODE_DIR:-$HOME/nifty-forecast}"
OUT="${NR_DATA_DIR:-$HOME/nifty-research-data}"
ENVF="$HOME/.nifty_forecast_env"
KEY="$HOME/.ssh/nifty_forecast_deploy"

[ -f "$ENVF" ] || { echo "missing $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
export NR_DATA_DIR="$OUT"
mkdir -p "$OUT"

cd "$CODE" || exit 1
nice -n 10 python3 -m research.fetch_minutes "$@"
rc=$?

# A test run with --only is not pushed
case " $* " in *" --only "*) echo "test run: not pushed (data is in $OUT)"; exit $rc;; esac

if [ -z "${GIT_SSH_COMMAND:-}" ] && [ -f "$KEY" ]; then
  export GIT_SSH_COMMAND="ssh -i $KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15"
fi
REMOTE="$(git -C "$CODE" remote get-url origin)"
cd "$OUT" || exit 1
if [ ! -d .git ]; then
  git init -q
  git checkout -q -b research-data
  git remote add origin "$REMOTE"
  printf 'raw/\n*.tmp\n' > .gitignore
fi
git config user.name  >/dev/null || git config user.name  "nifty-research"
git config user.email >/dev/null || git config user.email "nifty-research@localhost"
git add -A
git diff --cached --quiet || git commit -qm "1-minute data $(date -u +%Y-%m-%dT%H:%MZ)"
if git push -q -f origin HEAD:research-data; then
  echo "pushed to the research-data branch"
else
  echo "PUSH FAILED. The data is safe in $OUT; run this script again later to retry the push."
  exit 1
fi
exit $rc
