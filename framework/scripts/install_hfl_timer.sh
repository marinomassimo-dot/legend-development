#!/bin/bash
# Run once as the local, bound PLAN user from the primary LEGEND checkout.
set -euo pipefail
umask 077
root=$(git rev-parse --show-toplevel)
cd "$root"
[[ $root =~ ^/[a-zA-Z0-9._/-]+$ && -d .git && $(git branch --show-current) == main ]]
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
codex queue --help >/dev/null
pin=$(/usr/bin/python3 -IB - <<'PY'
import os, hashlib, pathlib, uuid
route = uuid.UUID(pathlib.Path("files/hfl20.plan").read_text().strip())
if route != uuid.UUID(os.environ["CODEX_THREAD_ID"]):
    raise SystemExit("Install only from the verified PLAN chat")
print(hashlib.sha256(str(route).encode()).hexdigest())
PY
)
units="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
name=legend-harness-feedback
mkdir -p "$units"
temp=$(mktemp -d)
cleanup_units() {
    for file in "$temp/$name.service" "$temp/$name.timer"; do
        if [[ -f "$file" ]]; then unlink "$file"; fi
    done
    rmdir "$temp"
}
trap cleanup_units EXIT
cat >"$temp/$name.service" <<EOF
[Unit]
Description=LEGEND Loop 4 local feedback recovery
ConditionPathExists=$root/files/hfl20.plan

[Service]
Type=oneshot
WorkingDirectory=$root
Environment=PATH=%h/.local/bin:/usr/local/bin:/usr/bin:/bin
UMask=0077
TimeoutStartSec=45
ExecCondition=/bin/sh -c 'test "\$(git branch --show-current)" = main'
ExecStart=/usr/bin/python3 -IB framework/scripts/harness_feedback.py --sweep $pin
EOF
cat >"$temp/$name.timer" <<EOF
[Unit]
Description=Check for overdue LEGEND feedback

[Timer]
OnCalendar=*:0/15
Persistent=true

[Install]
WantedBy=timers.target
EOF
systemd-analyze --user verify "$temp/$name.service" "$temp/$name.timer"
for file in "$name.service" "$name.timer"; do
    if [[ -e "$units/$file" || -L "$units/$file" ]]; then
        cmp -s "$temp/$file" "$units/$file" || { echo "Review existing $file before replacing it" >&2; exit 1; }
    fi
done
for file in "$name.service" "$name.timer"; do
    [[ -e "$units/$file" ]] || install -m 600 "$temp/$file" "$units/$file"
done
systemctl --user daemon-reload
systemctl --user enable --now "$name.timer"
systemctl --user start "$name.service"
systemctl --user is-active "$name.timer"
