#还记得作业 1里的 hailstone 函数吗？首先，选择一个正整数 n 作为起始值。
# 如果 n 是偶数，则将其除以 2。如果 n 是奇数，则将其乘以 3 并加 1。
# 重复此过程，直到 n 为 1。完成这个 hailstone 函数的递归版本。
# 这个版本会打印冰雹序列的值，并返回序列的长度（步数）。
def hailstone(n):
    """Print out the hailstone sequence starting at n, 
    and return the number of elements in the sequence.
    >>> a = hailstone(10)
    10
    5
    16
    8
    4
    2
    1
    >>> a
    7
    >>> b = hailstone(1)
    1
    >>> b
    1
    """
    print(n)
    if n % 2 == 0:
        return even(n)
    else:
        return odd(n)

def even(n):
    return 1+hailstone(n//2)

def odd(n):
    "*** YOUR CODE HERE ***"
    if n==1:
        return 1
    else:
        return 1+hailstone(3*n+1)