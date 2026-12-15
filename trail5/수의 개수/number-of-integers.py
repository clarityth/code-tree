n, m = map(int, input().split())
arr = list(map(int, input().split()))
queries = [int(input()) for _ in range(m)]

# Please write your code here.
from bisect import bisect_left, bisect_right
for q in queries:
    print(bisect_right(arr, q) - bisect_left(arr, q))

