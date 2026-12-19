#!/bin/zsh
# Render + encode lessons strictly one after another (never two Blender processes at once):
#   ./render_queue.sh EDU-004 EDU-001 ...
# Waits for any running Blender render first, and pauses while free disk space is under 900 MB.
cd "${0:A:h}"
LOG=/private/tmp/claude-501/s/848448292102/scratchpad
for id in "$@"; do
  while pgrep -f "^/Applications/Blender.app/Contents/MacOS/Blender -b" > /dev/null; do sleep 10; done
  while (( $(df -k ~ | tail -1 | awk '{print $4}') < 900000 )); do echo "$id waiting for disk" >> $LOG/queue.log; sleep 120; done
  f="edu_${id#EDU-}.py"; s=$(date +%s)
  blender -b -P "$f" > "$LOG/r_${id}.log" 2>&1
  python3 post.py "$id" >> "$LOG/r_${id}.log" 2>&1
  echo "$id render+post $(( $(date +%s) - s ))s rc=$?" >> $LOG/queue.log
done
