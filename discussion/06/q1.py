#在下面的表达式的空白处填上名称和括号，让它计算出大于2024的最小斐波那契数。
# 讨论一下哪些内置函数可能有用，比如 map, filter, list, any, all 等 (点击函数名可以查看文档)。 
# 尽量不要用 Python 直接跑，先想清楚答案。 只有小组都同意答案正确的时候再运行代码，不要瞎猜。
def gen_fib():
    n, add = 0, 1
    while True:
        yield n
        n, add = n + add, n

print(next(filter(lambda n: n > 2024, gen_fib())))