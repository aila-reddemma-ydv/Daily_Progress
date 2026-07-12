def valid(s):
    stack=[]
    pairs={
        ')':'(',
        ']':'[',
        '}':'{'
    }
    for i in s:
        if i in '({[':
            stack.append(i)
        else:
            if not stack:
                return False
            if stack.pop()!=pairs[i]:
                return False
    return len(stack)==0
print(valid('{[()]}'))