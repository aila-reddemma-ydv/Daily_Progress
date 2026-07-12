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

def infix_prefix(exp):
    temp=""
    #1-reverse infix expression
    exp=exp[::-1]
    #swap braces (-) and )-(
    for ch in exp:

        if ch=='(':
            temp+=')'

        elif ch==')':
            temp+='('   

        else:
            temp+=ch
    
    #perform postfux for resulted temp
    postfix=infix_postfix(temp)

    #reverse of postfix is prefix
    prefix=postfix[::-1]

    return prefix
            
n=input("enter infix expression:")
print(infix_prefix(n))