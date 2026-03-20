#Sevens 游戏：圆圈中的玩家从 1 开始顺时针计数。
# （起始玩家说 1，左边的玩家说 2，依此类推。）如果数字能被7整除，或者包含数字7，就切换方向。
# 数字必须以 每分钟 60 拍 的节拍说出。
# 如果有人在不是他们回合的时候说了一个数字，或者有人在他们的回合中错过了节拍，游戏就会结束。
#例如，5 个人会这样数到 20：

#玩家 1 说 1
#玩家 2 说 2
#玩家 3 说 3
#玩家 4 说 4
#玩家 5 说 5
#玩家 1 说 6
#玩家 2 说 7  # 改为逆时针
#玩家 1 说 8
#玩家 5 说 9
#玩家 4 说 10
#玩家 3 说 11
#玩家 2 说 12
#玩家 1 说 13
#玩家 5 说 14 # 改回顺时针
#玩家 1 说 15
#玩家 2 说 16
#玩家 3 说 17 # 改回逆时针
#玩家 2 说 18
#玩家 1 说 19
#玩家 5 说 20


#实现 sevens 函数，该函数接受一个正整数 n 和玩家数量 k。它返回 k 个玩家中，谁会说出数字 n。你可以调用 has_seven 函数。
# 解决这个问题的一个好办法是模拟这个游戏，直到第 n 轮。
# 这个实现需要跟踪几个变量：最终的数字 n，当前的数字 i，说出数字 i 的玩家 who，以及决定下一个玩家的 direction (方向)，
# 这个方向可以是递增或者递减。direction 用 1 代表递增，-1 代表递减，并在两者之间切换。
def sevens(n, k):
    """Return the (clockwise) position of who says n among k players.

    >>> sevens(2, 5)
    2
    >>> sevens(6, 5)
    1
    >>> sevens(7, 5)
    2
    >>> sevens(8, 5)
    1
    >>> sevens(9, 5)
    5
    >>> sevens(18, 5)
    2
    """
    def f(i, who, direction):
        if i == n:
            return who
        "*** YOUR CODE HERE ***"
        def who_is_next():
            if who==k and direction==1:
                return 1
            elif who==1 and direction==-1:
                return k
            else:
                return who+direction
        def direction_changed():
            if has_seven(i+1) or (i+1) % 7==0:
                return -direction
            else:
                return direction
        return f(i+1,who_is_next(),direction_changed())
    return f(1, 1, 1)

def has_seven(n):
    if n == 0:
        return False
    elif n % 10 == 7:
        return True
    else:
        return has_seven(n // 10)