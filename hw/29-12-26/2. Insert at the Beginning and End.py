class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insertAtBeginning(self, data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode

    def insertAtEnd(self, data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = newNode

    def display(self):
        curr = self.head
        res = []
        while curr:
            print(curr.data, end=" → " if curr.next else "\n")
            curr = curr.next

sll = SinglyLinkedList()
for val in:
    sll.insertAtEnd(val)

sll.insertAtBeginning(5)
sll.insertAtEnd(40)
sll.display()
