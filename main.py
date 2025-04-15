from collections import Counter
nShoes = int(input())
shoes = list(map(int, input().split()))
countShoes = Counter(shoes)
ncust = int(input())
totalPrice = 0
for i in range(ncust):
    shoesPaid = list(map(int, input().split()))
    if shoesPaid[0] in countShoes:
        curCount = countShoes[shoesPaid[0]]
        if curCount != 0:
            totalPrice += shoesPaid[1]
            countShoes[shoesPaid[0]] = curCount - 1
print(totalPrice)
