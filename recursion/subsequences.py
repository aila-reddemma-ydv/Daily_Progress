def gss(s,ans):
    if(len(s)==0):
        print(ans)
        return
    gss(s[1:],ans+s[0])#pick
    gss(s[1:],ans)#not pick
def main():
    s=input("enter string:")
    gss(s,"")
if __name__=='__main__':
    main()
