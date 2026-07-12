def presedence(op):

    if op == '+' or op == '-':
        return 1

    elif op ==' *' or op == '/':
        return 2

    elif op == '^':
        return 3

    return 0

def infix_postfix(exp):
    stack=[]
    postfix=""

    for ch in exp:

        #1-check char is alpha or num if it is true ad to post fix
        if ch.isalnum():
            postfix+=ch
        
        #check for parenthesis
        elif ch=='(':
            stack.append(ch)

        #if parenthesis ends ,between parenthesis the operatores add to postfix
        elif ch==')':

            while stack and stack[-1]!='(':
                postfix+=stack.pop()

            stack.pop()#remove parenthesis

        #it is for operators
        else:

            while stack and (presedence(stack[-1]) >= presedence(ch)):
                postfix+=stack.pop()

            stack.append(ch)
        
    while stack:
        postfix+=stack.pop()

    return postfix
        
n=input("enter infix expression:")
print(infix_postfix(n))