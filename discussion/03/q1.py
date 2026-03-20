#实现 swipe，它逐行打印参数 n 的数字，先向后，然后向前。 最左边的数字只打印一次。
#  不要使用 while 或 for 或 str。（当然要使用递归！）
def swipe(n):
    """Print the digits of n, one per line, first backward then forward.

    >>> swipe(2837)
    7
    3
    8
    2
    8
    3
    7
    """
    if n < 10:
        print(n)
    else:
        "*** YOUR CODE HERE ***"
        n,last=n//10,n % 10
        print(last)
        swipe(n)
        print(last)