def reverse(s):
    stack=[]
    for i in s:
        stack.append(i)
    res=""
    while stack:
        res+=stack.pop()
    return res
print(reverse("python"))