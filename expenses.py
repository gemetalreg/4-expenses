expenses = [123, 78, 45, 90, 54, 768, 45]

_sum = sum(expenses)
avg = _sum / len(expenses)
_min = min(expenses)
_max = max(expenses)

expenses_stat = (_min, _max, _sum)

print(expenses_stat)
