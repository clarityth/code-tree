n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
from heapq import heappush, heappop

pq = []
for a in arr:
    heappush(pq, a)
    if len(pq) < 3:
        print(-1)
        continue

    ans = 1
    temp = []
    for i in range(3):
        min_v = heappop(pq)
        ans *= min_v
        temp.append(min_v)

    for t in temp:
        heappush(pq, t)

    print(ans)