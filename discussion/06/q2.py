#实现一个生成器函数 differences，它接收一个非空的数字迭代器 t 作为参数。
#  这个函数会生成 t 中每对相邻元素的差。 如果 t 迭代了 n 个数，那么 differences 应该生成 n-1 个值。
def differences(t):
    """Yield the differences between adjacent values from iterator t.

    >>> list(differences(iter([5, 2, -100, 103])))
    [-3, -102, 203]
    >>> next(differences(iter([39, 100])))
    61
    """
    "*** YOUR CODE HERE ***"
    pre=next(t)
    for x in t:
        yield x-pre
        pre=x