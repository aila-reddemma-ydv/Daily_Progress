def subset(ar,sum,i):
    if sum==0:
        return 1
    if sum<0 or i==len(ar):
        return 0
    return subset(ar,sum-ar[i],i+1)+subset(ar,sum,i+1)#pick+non-pick
s=int(input("enter sum:"))
l=list(map(int,input().split()))
print(subset(l,s,0))