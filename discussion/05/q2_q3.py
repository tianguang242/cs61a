#实现 has_path 函数，它接收一棵树 t 和一个列表 p 作为参数。
# 这个函数要返回的是：从树 t 的根节点开始，是否存在一条路径，其上的标签依次为列表 p 中的值。 
# 举个例子，t1 有一条从根节点开始，标签为 [3, 5, 6] 的路径，但没有标签为 [3, 4, 6] 或者 [5, 6] 的路径。
def tree(label, branches=[]):
    for branch in branches:
        assert is_tree(branch), 'branches must be trees'
    return [label] + list(branches)

def label(tree):
    return tree[0]

def branches(tree):
    return tree[1:]

def is_leaf(tree):
    return not branches(tree)

def is_tree(tree):
    if type(tree) != list or len(tree) < 1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True
def has_path(t, p):
    """Return whether tree t has a path from the root with labels p.

    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> has_path(t1, [5, 6])        # This path is not from the root of t1
    False
    >>> has_path(t2, [5, 6])        # This path is from the root of t2
    True
    >>> has_path(t1, [3, 5])        # This path does not go to a leaf, but that's ok
    True
    >>> has_path(t1, [3, 5, 6])     # This path goes to a leaf
    True
    >>> has_path(t1, [3, 4, 5, 6])  # There is no path with these labels
    False
    """
    if p == [label(t)]:  # when len(p) is 1
        return True
    elif label(t) !=p[0] :
        return False
    else:
        "*** YOUR CODE HERE ***"
        for b in branches(t):
            if has_path(b,p[1:]):
                return True       
    return False
#实现 find_path，它接受一个带有唯一标签的树 t 和一个值 x。
# 它返回一个列表，其中包含从 t 的根到标记为 x 的节点的路径上的节点标签
def find_path(t, x):
    """
    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> find_path(t1, 5)
    [3, 5]
    >>> find_path(t1, 4)
    [3, 4]
    >>> find_path(t1, 6)
    [3, 5, 6]
    >>> find_path(t2, 6)
    [5, 6]
    >>> print(find_path(t1, 2))
    None
    """
    if label(t)==x:
        return [x]
    for b in branches(t):
        path=find_path(b,x)
        if path:
            return [label(t)]+path
    return None