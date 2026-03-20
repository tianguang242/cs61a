#实现 is_prime 函数，该函数接受一个大于 1 的整数 n。如果 n 是质数，则返回 True，否则返回 False。
# 尝试按照下面的方法，用递归实现它，而不使用 while（或 for）语句。
#def is_prime(n):
#    assert n > 1
#    i = 2
#    while i < n:
#        if n % i == 0:
#            return False
#        i = i + 1
#    return True
def is_prime(n):
    """Returns True if n is a prime number and False otherwise.
    >>> is_prime(2)
    True
    >>> is_prime(16)
    False
    >>> is_prime(521)
    True
    """
    "*** YOUR CODE HERE ***"
    assert n>1
    def help(m):
        """ Help n stay unchanged """
        if m==1:
            return True
        elif n %m==0:
            return False
        else:
            return help(m-1)
    return help(n-1)