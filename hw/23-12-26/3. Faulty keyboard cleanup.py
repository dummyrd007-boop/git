def clean_keyboard(s):
    if len(s) <= 1:
        return s
    if s[0] == s[1]:
        return clean_keyboard(s[1:])
    return s[0] + clean_keyboard(s[1:])


print(clean_keyboard("aabbccaa"))
