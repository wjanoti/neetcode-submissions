class ListNode:
    def __init__(self, val, next):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None

    def __str__(self):
        s = ""
        ptr = self.head
        while ptr != None:
            s+=str(ptr.val)
            ptr = ptr.next
        return s

    def get(self, index: int) -> int:
        ptr = self.head
        i = 0
        while ptr is not None:
            if i == index:
                return ptr.val
            ptr = ptr.next
            i +=1
        return -1

    def addAtHead(self, val: int) -> None:
        new_head = ListNode(val, self.head)
        self.head = new_head

    def addAtTail(self, val: int) -> None:
        if self.head is None:
            self.head = ListNode(val, None)
            return
        
        tail = self.head

        while tail.next != None:
            tail = tail.next
        tail.next = ListNode(val, None)

    def addAtIndex(self, index: int, val: int) -> None:
        if index == 0:
            return self.addAtHead(val)

        prev = self.head
        for _ in range(index - 1):
            if prev is None:
                return
            prev = prev.next

        if prev is None:  # index > length
            return

        prev.next = ListNode(val, prev.next)


    def deleteAtIndex(self, index: int) -> None:
        if self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
            if prev is None:
                return

        if prev.next is None:  # index >= length
            return

        prev.next = prev.next.next
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)