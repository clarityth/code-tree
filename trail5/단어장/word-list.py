n = int(input())
words = [input() for _ in range(n)]

# Please write your code here.
from collections import defaultdict

alpha_cnt = defaultdict(int)
for w in words:
    alpha_cnt[w] += 1

a_list = list(alpha_cnt.items())
a_list.sort(key=lambda x: x[0])

for (v_str, v_cnt) in a_list:
    print(v_str, v_cnt)