import os, sys
pairs = {')':'(', ']':'[', '}':'{'}
opens = set('([{')
def balanced(line):
    stack = []
    for ch in line:
        if ch in opens:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
src = sys.argv[1] if len(sys.argv) > 1 else "/input/input.txt"
with open(src, encoding="utf-8") as f:
    lines = f.read().splitlines()
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write("\n".join("true" if balanced(l) else "false" for l in lines))
