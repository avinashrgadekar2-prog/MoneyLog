import sys, json
# input lines: shot|size|angle|subject|setting
n = sys.argv[1]; d = {}
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    p = [x.strip() for x in line.split('|')]
    d[p[0]] = dict(size=p[1], angle=p[2], subject=p[3], setting=p[4] if len(p) > 4 else '')
json.dump(d, open(f'/tmp/claude-0/s/928145969146/scratchpad/content/v{n}.json', 'w'), indent=0)
print(n, len(d))
