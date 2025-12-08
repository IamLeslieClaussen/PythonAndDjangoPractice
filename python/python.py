def func(n):
    return lambda a: a * n

print(type(func(3)))

def price_calc(start, hourly_rate):
    return lambda hours: start + hourly_rate 

walking_cost = price_calc(10,30)

print(walking_cost(2))  # Output: 70