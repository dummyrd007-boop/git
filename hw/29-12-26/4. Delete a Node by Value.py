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

    def deleteByValue(self, val):
        if not self.head:
            print("List is empty")
            return
        if self.head.data == val:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next and curr.next.data != val:
            curr = curr.next
        if curr.next:
            curr.next = curr.next.next
        else:
            print("Value not found")

    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" → " if curr.next else "\n")
            curr = curr.next

sll = SinglyLinkedList()
for val in:
    sll.append(val)

sll.deleteByValue(20)
sll.display()
