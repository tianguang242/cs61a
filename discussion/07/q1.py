#draw 函数接受一个列表 hand 和一个唯一的非负整数列表 positions，它们都小于 hand 的长度。对于 positions 里的每个 p，
# 这个函数会移除 hand[p]，然后返回一个列表，列表里的元素是按照它们在 hand 中出现的顺序排列的 (而不是按照 positions 里的顺序)。
# 在每个空里填入以下名称之一：list, map, filter 等等。想了解这些函数的功能，可以参考内置函数和列表方法的文档。
def draw(hand, positions):
    """Remove and return the items at positions from hand.

    >>> hand = ['A', 'K', 'Q', 'J', 10, 9]
    >>> draw(hand, [2, 1, 4])
    ['K', 'Q', 10]
    >>> hand
    ['A', 'J', 9]
    """
    return list(reversed( [hand.pop(i) for i in reversed(sorted(positions))] ))