n = int(input())
s = set(map(int, input().split()))
m = int(input())
for _ in range(m):
    inputAdd = input().split()
    if inputAdd[0] == "pop":
        s.pop()
        continue
    if inputAdd[0] == "remove":
        s.remove(int(inputAdd[1]))
        continue
    if inputAdd[0] == "discard":
        s.discard(int(inputAdd[1]))
print(sum(s))
