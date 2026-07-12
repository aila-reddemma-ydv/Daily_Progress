class AccountHolder:
    def __init__(self):
       # self._bal=1000#{'_bal': 1000}
       self.__bal=1000#data mangling {'_AccountHolder__bal': 1000, '__bal': 2000}
    ''' one type of property
    def get_bal(self):
        print("get_bal() called")
        return self.__bal
    def set_bal(self,amt):
        print("set_bal() called")
        if amt<0:
            print("invalid amount")
        else:
            self._bal=amt
    bal=property(get_bal,set_bal)#1 type'''
    @property
    def bal(self):
        print("get_bal() called")
        return self.__bal
    @bal.setter
    def bal(self,amt):
        print("set_bal() called")
        if amt<0:
            print("invalid amount")
        else:
            self._bal=amt
a=AccountHolder()
#print(a.__dict__)#{'_bal': 1000}
#print(a.__bal)#error
#print(a._AccountHolder__bal)#no error
print(a.bal)
a.bal=3000
print(a.bal)
'''get_bal() called
1000
set_bal() called
get_bal() called
1000'''
 