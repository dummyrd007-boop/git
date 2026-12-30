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

    def insertionAtPos(self,data,position):
        newNode=Node(data)
        if position<1:
            print("invalid position")
            return 
        if position==1:
            newNode.next=self.head
            if self.head is not None:
                self.head.prev=newNode
            self.head=newNode
            return 
        current=self.head
        for i in range(position-2):
            if current is None:
                print("invalid position")
                return 
            current=current.next
        if current is None:
            print("invalid position")
            return
        newNode.next=current.next
        newNode.prev=current
        if current.next is not None:
            current.next.prev=newNode
        current.next=newNode

    def deletionAtBeg(self):
        if self.head is None:
            print("List is empty")
            return 
        self.head=self.head.next
        if self.head is not None:
            self.head.prev=None
        
    def display(self):
        current=self.head
        while current is not None:
            print(current.data,end=" <-> ")
            current=current.next
        print("None")

    def deletionAtEnd(self):
        if self.head is None:
            print("List is empty")
            return 

        current=self.head
        while current.next is not None:
            current=current.next
        current.prev.next=None

    def deletionAtPos(self,position):
        if self.head is None:
            print("List is empty")
            return
        if position<1:
            print("invalid position")
            return 
        if position==1:
            self.head=self.head.next
            if self.head is not None:
                self.head.prev=None
            return
        current=self.head
        for i in range(position-1):
            if current is None:
                print("invalid position")
                return
            current=current.next
        if current is None:
            print("invalid position")
            return
        current.prev.next=current.next
        if current.next is not None:
            current.next.prev=current.prev

            


dll=DLL()
dll.insertionAtBeg(30)
dll.insertionAtPos(20,1)
dll.insertionAtBeg(10)
dll.insertionAtEnd(40)
dll.display() #10 <-> 20 <-> 30 <-> 40 <-> None
dll.deletionAtPos(2)
dll.display() # 10 <-> 30 <-> 40 <-> None



