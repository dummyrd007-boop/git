class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def insertAtBeg(self,data):
        newNode=Node(data)
        newNode.next=self.head
        self.head=newNode

    def insertAtEnd(self,data):
        newNode=Node(data)
        if self.head is None:
            newNode.next=self.head
            self.head=newNode
        current=self.head
        while current.next is not None:
            current=current.next
        current.next=newNode
            
        

    def display(self):
        current=self.head
        while current is not None:
            print(current.data,end=" -> ")
            current=current.next
        print("None")
        
sll=SLL()

sll.insertAtBeg(30)
sll.insertAtBeg(20)
sll.insertAtBeg(10)
sll.insertAtEnd(40)
sll.display()

'''
10 -> 20 -> 30 -> 40 -> None
'''
