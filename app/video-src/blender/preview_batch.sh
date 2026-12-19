#!/bin/zsh
# Sequential preview stills (after any running queue): ./preview_batch.sh "EDU-001:200,380" "EDU-006:300" ...
cd "${0:A:h}"
while pgrep -f "render_queue.sh" > /dev/null || pgrep -f "^/Applications/Blender.app/Contents/MacOS/Blender -b" > /dev/null; do sleep 5; done
for job in "$@"; do
  while (( $(df -k ~ | tail -1 | awk '{print $4}') < 900000 )); do sleep 120; done
  id=${job%%:*}; fr=${job#*:}
  blender -b -P "edu_${id#EDU-}.py" -- --preview "$fr" --scale 50 > "/private/tmp/claude-501/s/848448292102/scratchpad/p_${id}.log" 2>&1
  echo "$id preview done" >> /private/tmp/claude-501/s/848448292102/scratchpad/preview.log
done
