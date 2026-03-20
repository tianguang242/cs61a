#定义 skip_factorial 函数的基本情形，该函数返回从 n 开始的每隔一个正整数的乘积。
def skip_factorial(n):
    """Return the product of positive integers n * (n - 2) * (n - 4) * ...

    >>> skip_factorial(5) # 5 * 3 * 1
    15
    >>> skip_factorial(8) # 8 * 6 * 4 * 2
    384
    """
    if n<3:
        return n
    else:
        return n * skip_factorial(n - 2)