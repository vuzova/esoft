def is_valid(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for e in s:
        if e in pairs.values():
            stack.append(e)
        else:
            if not stack or stack[-1] != pairs[e]:
                return False
            stack.pop()

    return not stack

print(is_valid("()[]{}"))