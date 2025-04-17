from collections import deque
n = int(input())
deq = deque([])
for _ in range(n):
    userIn = input().split()
    if userIn[0] == "append":
        deq.append(int(userIn[1]))
        continue
    if userIn[0] == "appendleft":
        deq.appendleft(int(userIn[1]))
        continue
    if userIn[0] == "pop":
        deq.pop()
        continue
    if userIn[0] == "popleft":
        deq.popleft()
        continue
for i in deq:
    print(f"{i}", end=" ")
