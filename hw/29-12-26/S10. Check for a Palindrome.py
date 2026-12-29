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

    def isPalindrome(self):
        if not self.head or not self.head.next:
            return True

        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev = None
        curr = slow
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        first = self.head
        second = prev
        while second:
            if first.data != second.data:
                return False
            first = first.next
            second = second.next
        return True

sll1 = SinglyLinkedList()
for val in:
    sll1.append(val)
print(sll1.isPalindrome())

sll2 = SinglyLinkedList()
for val in:
    sll2.append(val)
print(sll2.isPalindrome())
