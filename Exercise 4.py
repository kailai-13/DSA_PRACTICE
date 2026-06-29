#4.A

class Node:
    def __init__(self, x):
        self.val = x
        self.npx = 0


prev = 0
cur = head

while cur:
    print(cur.val)
    nxt = prev ^ cur.npx
    prev = id(cur)
    cur = getNode(nxt)


def chain(t, k):
    i = k % len(t)
    for x in t[i]:
        if x == k:
            return True
    return False


def probe(t, k):
    n = len(t)
    i = k % n

    while t[i] is not None:
        if t[i] == k:
            return True
        i = (i + 1) % n

    return False




#4.B

import hashlib


def bad_hash(x):
    return hashlib.sha256(str(x).encode()).hexdigest()


def good_hash(x):
    h = 2166136261
    for c in str(x):
        h ^= ord(c)
        h *= 16777619
        h &= 0xffffffff
    return h
