m = int(input())
listM = list(map(int, input().split()))
n = int(input())
listN = list(map(int, input().split()))
joinM = set(listM).difference(set(listN))
joinN = set(listN).difference(set(listM))

result = list(joinN.union(joinM))
result.sort()

for i in result:
    print(i)
