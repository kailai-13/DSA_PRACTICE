#3A
class Queue:
    def __init__(self):
        self.a = []
        self.b = []

    def push(self, x):
        self.a.append(x)

    def pop(self):
        if not self.b:
            while self.a:
                self.b.append(self.a.pop())
        if not self.b:
            return -1
        return self.b.pop()

    def front(self):
        if not self.b:
            while self.a:
                self.b.append(self.a.pop())
        if not self.b:
            return -1
        return self.b[-1]

    def empty(self):
        return len(self.a) == 0 and len(self.b) == 0
#3B
class Node:
    def __init__(self, x):
        self.val = x
        self.prev = None
        self.next = None


class Browser:
    def __init__(self, x):
        self.cur = Node(x)

    def visit(self, x):
        t = Node(x)
        self.cur.next = t
        t.prev = self.cur
        self.cur = t

    def back(self, k):
        while k and self.cur.prev:
            self.cur = self.cur.prev
            k -= 1
        return self.cur.val

    def forward(self, k):
        while k and self.cur.next:
            self.cur = self.cur.next
            k -= 1
        return self.cur.val