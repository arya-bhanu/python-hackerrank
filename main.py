from collections import OrderedDict
n = int(input())
orderedDict = OrderedDict()
for _ in range(n):
    inputItem = input().split()
    words = ""
    val = 0
    for x in inputItem:
        if x.isnumeric():
            val = int(x)
        else:
            words += f"{x} "
    if words not in orderedDict:
        orderedDict[words] = val
    else:
        orderedDict[words] += val
for key, val in orderedDict.items():
    print(f"{key}{val}")
