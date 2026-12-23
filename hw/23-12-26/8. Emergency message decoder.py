def decodemessage(s):
    if len(s) == 0:
        return ""
    first = s[0]
    if first.isdigit():
        return ("*" * int(first)) + decodemessage(s[1:])
    else:
        return first + decodemessage(s[1:])

s = "a3b0c2"
print(decodemessage(s))
