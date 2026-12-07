#Accepts a variable number of positional arguments and collects them into a tuple.
def total(*args):
    ans = 0

    for n in args:
        ans += n

    return ans

total(10, 20)         # 30
total(10, 20, 30)     # 60