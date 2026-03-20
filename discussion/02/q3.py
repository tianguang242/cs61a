#实现函数 find_digit, 该函数接收一个正整数 k 作为参数, 并返回另一个函数. 
# 返回的函数接收一个正整数 x 作为参数, 并返回 x 从右往左数的第 k 位数字. 如果 x 的位数不足 k 位, 则返回 0.

#例如，在数字 4567 中，7 是从右边开始数的第 1 位数字，6 是从右边开始数的第 2 位数字，而从右边开始数的第 5 位数字是 0
# （因为只有 4 位数字）。
def find_digit(k):
    """Returns a function that returns the kth digit of x.
    >>> find_digit(2)(3456)
    5
    >>> find_digit(2)(5678)
    7
    >>> find_digit(1)(10)
    0
    >>> find_digit(4)(789)
    0
    """
    assert k > 0
    "*** YOUR CODE HERE ***"
    def f(x):
        i=1
        while x!=0:
            if i<k:
                x=x //10
            else:
               return x % 10
            i+=1
        return 0
    return f