dict = {}
nAb = list(map(int, input().split()))
for i in range(1, nAb[0] + 1):
    x = input()
    if x not in dict:
        dict[x] = [i]
    else:
        currArr = dict[x]
        currArr.append(i)
        dict[x] = currArr
for i in range(nAb[1]):
    x = input()
    if x not in dict:
        print(-1)
    else:
        print(*dict[x])
