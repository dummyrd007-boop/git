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

    def display(self):
        current=self.head
        while current is not None:
            print(current.data,end=" -> ")
            current=current.next
        print("None")
        
sll=SLL()
sll.insertAtBeg(10)
sll.insertAtBeg(20)
sll.insertAtBeg(30)
sll.display()


'''
30 -> 20 -> 10 -> None
'''
