s = "abc##d"
stack = []

for ch in s:
    if ch != '#':
        stack.append(ch)
    elif stack:
        stack.pop()

print("".join(stack))
