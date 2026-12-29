class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = newNode

    def findNthFromEnd(self, n):
        if not self.head or n <= 0:
            print("Invalid input")
            return
        fast = self.head
        slow = self.head
        for i in range(n):
            if not fast:
                print("N is larger than list length")
                return
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        print(slow.data)

sll = SinglyLinkedList()
for val in:
    sll.append(val)

sll.findNthFromEnd(2)
