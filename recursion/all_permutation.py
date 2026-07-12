def Permutation(ar,fi):
    if(fi==len(ar)-1):
        print(ar)
        return
    for i in range(fi,len(ar)):
        ar[i],ar[fi]=ar[fi],ar[i]
        Permutation(ar,fi+1)
        ar[i],ar[fi]=ar[fi],ar[i]
def main():
    s=input("enter string:")
    ar=list(s)
    Permutation(ar,0)
if __name__=="__main__":
    main()

