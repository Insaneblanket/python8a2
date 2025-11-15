myset = {1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,4,4,4}
print(myset)

myset.add(5)
print(myset)

set1 = myset
set2 = {2,3,4,5,6,7}

diff = set1.difference(set2)
print(diff)

symdiff = set2.symmetric_difference(set1)
print(symdiff)