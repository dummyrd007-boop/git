class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
class DLL:
    def __init__(self):
        self.head=None
        
    def insertionAtBeg(self,data):
        newNode = Node(data)
        newNode.next = self.head
        if self.head is not None:
            self.head.prev = newNode
        self.head = newNode
        
    def insertionAtEnd(self,data):
        newNode=Node(data)
        if self.head is None:
            self.head=newNode
            return 
        current=self.head
        while current.next is not None:
            current=current.next
        current.next=newNode
        newNode.prev=current
        
    def display(self):
        current=self.head
        while current is not None:
            print(current.data,end=" <-> ")
            current=current.next
        print("None")


dll=DLL()
dll.insertionAtBeg(30)
dll.insertionAtBeg(20)
dll.insertionAtBeg(10)
dll.insertionAtEnd(40)
dll.display()


'''
10 <-> 20 <-> 30 <-> 40 <-> None
'''
