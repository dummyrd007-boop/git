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

    def insertAtPosition(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return
        newNode = Node(data)
        if pos == 1:
            newNode.next = self.head
            self.head = newNode
            return
        curr = self.head
        for i in range(1, pos - 1):
            if not curr:
                break
            curr = curr.next
        if not curr:
            print("Position out of bounds")
            return
        newNode.next = curr.next
        curr.next = newNode

    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" → " if curr.next else "\n")
            curr = curr.next

sll = SinglyLinkedList()
for val in:
    sll.append(val)

sll.insertAtPosition(25, 3)
sll.display()
