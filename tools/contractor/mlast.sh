# usage: mlast.sh out.png  -> mattes the two newest captures (older=white, newer=black)
T=/root/.claude/projects/-home-claude/94148224-fbea-5335-8a96-d9ec04c43bff/tool-results
set -- $1 $(ls -t $T/mcp-remote-devices-blob-* | head -2)
python3 /home/claude/batch1/matte.py $3 $2 $1
