# 1
nums = [1, 2, 3, 4, 5]
print(list(map(lambda x: x**2, nums)))

# 2
nums = [-2, -1, 0, 3, 5, -6, 7]
print(list(map(lambda x: x*2, filter(lambda x: x > 0, nums))))

# 3
strings = ["salom", "dunyo", "python"]
print(list(map(lambda s: s.upper(), strings)))

# 4
nums = [3, 4, 6, 7, 9, 12, 14]
print(list(filter(lambda x: x % 3 == 0, nums)))

# 5
import math
ebob = lambda a, b: math.gcd(a, b)
print(ebob(24, 36))