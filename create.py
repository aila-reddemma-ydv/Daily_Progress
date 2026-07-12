'''The collections module is one of Python's most useful built-in modules. It provides specialized container data types that extend the capabilities of standard data structures like list, dict, tuple, and set.

One of the most commonly used classes in this module is Counter.

Collections Module

The collections module provides additional data structures:

from collections import Counter, defaultdict, OrderedDict, deque, namedtuple

Main classes:

Counter
defaultdict
OrderedDict
deque
namedtuple
ChainMap
Counter

A Counter counts how many times each element appears.

Think of it as a dictionary where:

key = item
value = frequency'''

from collections import Counter

string="hello"

print(Counter(string))

c = Counter(red=5, blue=3)

print(c)

'''elements()

Returns each element repeated according to its count.'''



c1 = Counter("banana")

print(list(c1.elements()))

'''most_common()

Returns most frequent items.'''

print(c1.most_common(2))#it will return 2 greq and more than 2 freq elements

c1.update("apple")

print(c1)#add this string count to c1 simply add count





