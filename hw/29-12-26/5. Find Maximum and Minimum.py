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

    def findMaxMin(self):
        if not self.head:
            print("List is empty")
            return
        maxVal = self.head.data
        minVal = self.head.data
        curr = self.head.next
        while curr:
            if curr.data > maxVal:
                maxVal = curr.data
            if curr.data < minVal:
                minVal = curr.data
            curr = curr.next
        print(f"Maximum = {maxVal}, Minimum = {minVal}")

sll = SinglyLinkedList()
for val in:
    sll.append(val)

sll.findMaxMin()
