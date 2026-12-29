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

    def removeDuplicates(self):
        curr = self.head
        while curr and curr.next:
            if curr.data == curr.next.data:
                curr.next = curr.next.next
            else:
                curr = curr.next

    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" → " if curr.next else "\n")
            curr = curr.next

sll = SinglyLinkedList()
for val in:
    sll.append(val)

sll.removeDuplicates()
sll.display()
