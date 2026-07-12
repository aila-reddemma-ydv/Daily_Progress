def rop_cut(n,a,b,c):
    if n==0:
        return 0
    if n<-1:
        return -1
    piece=0
    piece=max(rop_cut(n-a,a,b,c),rop_cut(n-b,a,b,c),rop_cut(n-c,a,b,c))
    if piece==-1:
        return -1
    return piece+1
    
n=int(input("total length:"))
a=int(input("enter a:"))
b=int(input("enter b:"))
c=int(input("enter c:"))
print(rop_cut(n,a,b,c))