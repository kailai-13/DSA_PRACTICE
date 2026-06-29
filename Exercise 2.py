#2A
class Node:
    def __init__(self, x):
        self.val = x
        self.next = None
        self.random = None

def copyList(h):
    if not h:
        return None

    t = h
    while t:
        a = Node(t.val)
        a.next = t.next
        t.next = a
        t = a.next

    t = h
    while t:
        if t.random:
            t.next.random = t.random.next
        t = t.next.next

    t = h
    x = h.next
    y = x

    while t:
        t.next = t.next.next
        if y.next:
            y.next = y.next.next
        t = t.next
        y = y.next

    return x
#2B
def nxt(p, c):
    return p ^ c.npx