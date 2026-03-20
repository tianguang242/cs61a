from link import Link
def strange_loop():
    """Return a Link s for which s.rest.first.rest is s.

    >>> s = strange_loop()
    >>> s.rest.first.rest is s
    True
    """
    "*** YOUR CODE HERE ***"
    link : Link = Link(1,Link(1))
    s : Link = Link(1,link)
    link.rest.first = s
    return link