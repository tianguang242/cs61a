#树递归生成器函数具有与常规树递归函数类似的结构。 它们对于迭代所有可能性很有用。 无需构建结果列表并返回它，只需 yield 每个结果即可。
# 你需要找到一个递归分解 的方法： 也就是如何用更简单的递归调用来表达答案。 想一想递归调用会生成什么结果，然后怎么利用这些结果。
#定义。 对于正整数 n 和 m，用不超过 m 的数来划分 n，就是用一些不超过 m 的正整数相加，并且这些加数按非递减顺序排列，它们的和等于 n。
# 实现一个生成器函数 partition_gen，它接收正整数 n 和 m 作为参数。 
#这个函数会生成所有用不超过 m 的数来划分 n 的方案，每个方案用字符串表示。
def partition_gen(n, m):
    """Yield the partitions of n using parts up to size m.

    >>> for partition in sorted(partition_gen(6, 4)):
    ...     print(partition)
    1 + 1 + 1 + 1 + 1 + 1
    1 + 1 + 1 + 1 + 2
    1 + 1 + 1 + 3
    1 + 1 + 2 + 2
    1 + 1 + 4
    1 + 2 + 3
    2 + 2 + 2
    2 + 4
    3 + 3
    """
    assert n > 0 and m > 0
    if n == m:
        yield str(m)
    if n - m > 0:
        "*** YOUR CODE HERE ***"
        for p in partition_gen(n-m,m):
            yield str(p)+' + '+ str(m)
    if m > 1:
        "*** YOUR CODE HERE ***"
        yield from partition_gen(n,m-1)