class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def insert(head,data):
    newNode=Node(data)
    if head is None:
        head=newNode
        return newNode
    temp=head
    while temp.next:
        temp=temp.next
    temp.next=newNode
    return head
    