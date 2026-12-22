import sys
sys.setrecursionlimit(10**6)

n, m = map(int, input().split())
sequence = list(map(int, input().split()))
query = list(map(int, input().split()))

# Please write your code here.
from bisect import bisect_right

sorted_seq = sorted(sequence)

parent = list(range(len(sorted_seq)+1))

def find(a):
    if parent[a] != a:
        parent[a] = find(parent[a])
    return parent[a]

for q in query:
    r = bisect_right(sorted_seq, q)
    r = find(r)

    if parent[r] == 0:
        print(-1)
        continue
    else:
        print(sorted_seq[r-1])

    parent[r] = find(r-1)

