from collections import namedtuple
n = int(input())
cols = input().split()
Column = namedtuple('Column', cols)
totalCount = 0
for _ in range(n):
    rowIn = input().split()
    rowStored = Column(*rowIn)
    totalCount += int(rowStored.MARKS)
print("{:0.2f}".format(totalCount/n))
