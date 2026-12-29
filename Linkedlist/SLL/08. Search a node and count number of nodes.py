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
            return
        current=self.head
        while current.next is not None:
            current=current.next
        current.next=newNode

    def insertAtPos(self,data,position):
        if position<1:
            print("Invalid position")
            return 
        newNode =Node(data)
        if position==1:
            newNode.next=self.head
            self.head=newNode
            return 

        count=1
        current=self.head
        while current.next is not None and count<position-1:
            current=current.next
            count+=1
        if current is None:
            print("Invalid position")
            return 
        newNode.next=current.next
        current.next=newNode
        

    def deletionAtBeg(self):
        if self.head is None:
            print("List is empty")
            return
        self.head=self.head.next
        
    def deletionAtEnd(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is None:
            self.head=None
            return
        current=self.head
        while current.next.next is not None:
            current=current.next
        current.next=None

    
    def deletionAtPos(self,position):
        if position<1:
            print("Invalid position")
            return 
        
        if position==1:
            self.head=self.head.next
            return 

        count=1
        current=self.head
        while current.next is not None and count<position-1:
            current=current.next
            count+=1
        if current is None or current.next is None:
            print("Invalid position")
            return 
        current.next=current.next.next

    def search(self,target):
        current=self.head
        count=1
        while current is not None:
            if current.data==target:
                print(f"{target} found at position:{count}")
            count+=1
            current=current.next

    def countt(self):
        count=0
        current=self.head
        while current is not None:
            count+=1
            current=current.next
        print(f"The number of nodes are :{count}")
        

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
sll.insertAtPos(25,3) #10 -> 20 -> 25 -> 30 -> 40 -> None
sll.display()
sll.search(25)
sll.countt()
# sll.deletionAtPos(3) #10 -> 20 -> 30 -> 40 -> None
# sll.display()


'''
10 -> 20 -> 25 -> 30 -> 40 -> None
25 found at position:3
The number of nodes are :5
'''
