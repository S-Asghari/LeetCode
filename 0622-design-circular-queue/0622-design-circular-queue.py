class Node:
    def __init__(self, val = -1, prv = None, nxt = None):
        self.val = val
        self.prev = prv
        self.next = nxt


class MyCircularQueue:
    def __init__(self, k: int):
        self.cap = k # capacity
        self.size = 0
        self.head, self.tail = Node(), Node()
        self.head.next, self.tail.prev = self.tail, self.head


    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        node = Node(val = value)
        prv = self.tail.prev
        node.prev, node.next = prv, self.tail
        prv.next, self.tail.prev = node, node
        self.size += 1
        return True


    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        nxt = self.head.next.next
        self.head.next, nxt.prev = nxt, self.head
        self.size -= 1
        return True


    def Front(self) -> int: # first item added to the queue
        if self.isEmpty():
            return -1
        return self.head.next.val


    def Rear(self) -> int: # last item added to the queue
        if self.isEmpty():
            return -1
        return self.tail.prev.val


    def isEmpty(self) -> bool:
        return self.size == 0


    def isFull(self) -> bool:
        return self.size == self.cap


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()