s = int(input())

# Please write your code here.
l = 1
r = s

ans = 0
while l <= r:
    mid = (l + r) // 2
    cum_sum = mid*(mid+1) // 2
    if cum_sum <= s:
        ans = max(ans, mid)
        l = mid + 1
    else:
        r = mid - 1

print(ans)
