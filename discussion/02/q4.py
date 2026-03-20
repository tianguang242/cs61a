#实现 match_k，它接受一个整数 k，并返回一个函数，该函数接受一个变量 x，如果 x 中所有相隔 k 位的数字都相同，则返回 True。

#例如，match_k(2) 返回一个单参数函数，用于检查 x 中每隔 2 位的数字是否相同。

#对于 match_k(2)(1010)，x 的值为 1010，从左到右的数字依次为 1、0、1、0。因为 1 == 1 且 0 == 0，所以结果为 True。

#对于 match_k(2)(2010)，x 的值为 2010，从左到右的数字依次为 2、0、1、0。因为 2 != 1 且 0 == 0，所以结果为 False。
def match_k(k):
    """Returns a function that checks if digits k apart match.

    >>> match_k(2)(1010)
    True
    >>> match_k(2)(2010)
    False
    >>> match_k(1)(1010)
    False
    >>> match_k(1)(1)
    True
    >>> match_k(1)(2111111111111111)
    False
    >>> match_k(3)(123123)
    True
    >>> match_k(2)(123123)
    False
    """
    def check(x):
        while x // (10 ** k) > 0:
            if (x % 10)!=(x // (10 ** k)) % 10:
                return False
            x //= 10
        return True
    return check