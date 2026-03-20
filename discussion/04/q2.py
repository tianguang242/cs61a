#实现 max_product，它接受一个数字列表，并返回可以通过将列表中非连续元素相乘形成的最大乘积。
# 假设输入列表中的所有数字都大于或等于 1
def max_product(s):
    """Return the maximum product of non-consecutive elements of s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([])                 # The product of no numbers is 1
    1
    >>> max_product([2,1,1,1,2,1,1,2])
    8
    >>> max_product([10, 9, 8, 7])
    80
    >>> max_product([1, 2, 3, 4, 5])
    15
    """
    s=[1,1]+s
    def f(s,n):
        if len(s)==0:
            return 1
        else:
            x,li=s[0],s[n:]
            return max(x*f(li,n),x*f(li,n+1))
    return max(f(s,2),f(s[1:],2))