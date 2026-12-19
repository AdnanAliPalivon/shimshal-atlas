#!/bin/zsh
# after.sh <lesson-to-wait-for> <post-id or -> <ids to render...>: wait for a running render, post it, then queue more.
cd "${0:A:h}"
w=$1; p=$2; shift 2
while pgrep -f "^/Applications/Blender.app/Contents/MacOS/Blender -b -P edu_${w#EDU-}.py" > /dev/null; do sleep 5; done
[[ "$p" != "-" ]] && python3 post.py "$p" > "/private/tmp/claude-501/s/848448292102/scratchpad/post_${p}.log" 2>&1
./render_queue.sh "$@"
