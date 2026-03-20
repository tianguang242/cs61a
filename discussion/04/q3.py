#现 sums(n, m)，它接受总数 n 和最大值 m。
# 它返回所有列表的列表：总和为 n，仅包含高达 m 的正数，并且其中没有两个相邻的数字相同。
# 数字相同但顺序不同的列表都要返回。
# 以下是一个递归方法，与模板相符：对于从 1 到 m 的每个 k，构建所有总和为 n 且以 k 开头的列表，并将它们添加到 result 列表中。
def sums(n, m):
    """Return lists that sum to n containing positive numbers up to m that
    have no adjacent repeats.

    >>> sums(5, 1)
    []
    >>> sums(5, 2)
    [[2, 1, 2]]
    >>> sums(5, 3)
    [[1, 3, 1], [2, 1, 2], [2, 3], [3, 2]]
    >>> sums(5, 5)
    [[1, 3, 1], [1, 4], [2, 1, 2], [2, 3], [3, 2], [4, 1], [5]]
    >>> sums(6, 3)
    [[1, 2, 1, 2], [1, 2, 3], [1, 3, 2], [2, 1, 2, 1], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if n < 0:
        return []
    if n == 0:
        sums_to_zero = []     # The only way to sum to zero using positives
        return [sums_to_zero] # Return a list of all the ways to sum to zero
    result = []
    for k in range(1, m + 1):
        result = result + [ [k]+rest for rest in sums(n-k,m) if rest == [] or rest[0]!= k ]
    return result