import sys

input = sys.stdin.readline

n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.
from collections import defaultdict
y_set = defaultdict(int)
for x, y in points:
    before_val = y_set.get(x, float('inf'))
    min_val = min(before_val, y)
    y_set[x] = min_val

ans = 0
for v in y_set.values():
    ans += v
print(ans)