n, m = map(int, input().split())
arr = list(map(int, input().split()))
queries = [int(input()) for _ in range(m)]

# Please write your code here.
from collections import defaultdict

alphas = defaultdict(int)
for a in arr:
    alphas[a] += 1

for q in queries:
    print(alphas[q])

