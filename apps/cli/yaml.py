
# Tiny yaml shim so we don't pip install anything. Handles only key:value and nesting by two spaces.
import re
def safe_load(text):
    out = {}
    stack = [out]
    indents = [0]
    path = []
    last_key = None
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith('#'): continue
        indent = len(line) - len(line.lstrip(' '))
        while indents and indent < indents[-1]:
            indents.pop(); stack.pop(); path.pop()
        if ':' in line:
            key, val = line.strip().split(':',1)
            key, val = key.strip(), val.strip()
            if not val:
                cur = {}
                stack[-1][key] = cur
                stack.append(cur); indents.append(indent+2); path.append(key)
            else:
                if val.startswith('"') and val.endswith('"'): val = val[1:-1]
                stack[-1][key]=val
        else:
            pass
    return out
