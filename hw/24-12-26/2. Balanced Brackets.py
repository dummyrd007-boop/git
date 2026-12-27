s = "{[()]}"
stack = []

for ch in s:
    if ch in "{([":
        stack.append(ch)
    else:
        # 1. Catch closing brackets when there is no opening bracket
        if not stack:
            stack.append(ch)  # Make stack non-empty so it prints False
            break
        elif stack[-1] == "{" and ch == "}":
            stack.pop()
        elif stack[-1] == "[" and ch == "]":
            stack.pop()
        elif stack[-1] == "(" and ch == ")":
            stack.pop()
        # 2. Catch mismatched pairs like "(]"
        else:
            break

if len(stack) == 0:
    print(True)
else:
    print(False)
