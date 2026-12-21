n, m = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

# Please write your code here.
a_set = set(A)
b_set = set(B)
a_b = a_set - b_set
b_a = b_set - a_set
symetric_minus = a_b | b_a
print(len(symetric_minus))