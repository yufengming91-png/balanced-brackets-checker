import glob, os, sys
PAIRS = {')': '(', ']': '[', '}': '{'}
OPEN = set('([{')
def balanced(s):
    stack = []
    for ch in s:
        if ch in OPEN:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack[-1] != PAIRS[ch]:
                return False
            stack.pop()
    return not stack
def main():
    files = sorted(glob.glob('/input/*.in'))
    if not files:
        lines = sys.stdin.read().split('\n')
        if lines and lines[-1] == '': lines = lines[:-1]
        sys.stdout.write('\n'.join('true' if balanced(x) else 'false' for x in lines))
        return
    os.makedirs('/output', exist_ok=True)
    for path in files:
        with open(path, encoding='utf-8', errors='ignore') as f:
            text = f.read()
            lines = text.split('\n')
            if lines and lines[-1] == '': lines = lines[:-1]
        out = '/output/' + os.path.splitext(os.path.basename(path))[0] + '.out'
        with open(out, 'w', encoding='utf-8') as f:
            f.write('\n'.join('true' if balanced(x) else 'false' for x in lines))
            if lines:
                f.write('\n')
if __name__ == '__main__':
    main()
