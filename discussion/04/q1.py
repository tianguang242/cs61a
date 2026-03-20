#一只昆虫在一个 m x n 的网格里。 昆虫从左下角 (1, 1) 开始，想要到达右上角 (m, n)。 
# 昆虫只能向上或向右移动。 编写一个 paths 函数，输入网格的高度和宽度，返回昆虫从起点到终点的路径总数。
# 这个问题存在闭式解，但请尝试用递归方法来解决。
def paths(m, n):
    """Return the number of paths from one corner of an
    M by N grid to the opposite corner.

    >>> paths(2, 2)
    2
    >>> paths(5, 7)
    210
    >>> paths(117, 1)
    1
    >>> paths(1, 157)
    1
    """
    "*** YOUR CODE HERE ***"
    def path_to_goal(x,y):
        if x<m and y<n:
            return path_to_goal(x+1,y)+path_to_goal(x,y+1)
        elif  x==m and y<n:
             return path_to_goal(x,y+1)
        elif x<m and y==n:
             return path_to_goal(x+1,y)
        else:
             return 1
    return path_to_goal(1,1)