def is_lucky(n,counter):
    if n%counter==0:
        return False
    if n<counter:
        return True
    return is_lucky(n-(n//counter),counter+1)
n=int(input("enter the number:"))
print(is_lucky(n,2))