import sys
from bisect import bisect_left
from queue import LifoQueue

input = sys.stdin.readline

n, m = map(int, input().split())
arr = list(map(int, input().split()))
queries = [int(input()) for _ in range(m)]

# Please write your code here.
arr_set = set(arr)
for q in queries:
    if q in arr_set:
        print(bisect_left(arr, q)+1)
    else:
        print(-1)
