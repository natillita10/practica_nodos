


import Node


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node.Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        current = self.head
        while current.next != self.head:
            current = current.next

        current.next = new_node
        new_node.next = self.head

    def display(self):
        if self.head is None:
            print("Empty list")
            return

        current = self.head
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.head:
                break
        print("(back to head)")

    def Josephus(self, k):
        current=self.head
        if self.head is None:
            return False
        while (current.next is not current):
            c=1
            while (c<k):
                prev=current 
                current=current.next
                c=c+1
            prev.next=current.next
            current.next=None
            current=prev.next
        current.next=None
        self.head=current
        return current.data
    

        