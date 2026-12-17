class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next: ListNode | None = None
 

class MyLinkedList:
    """ Linked list class """

    def __init__(self):
        self._dummy: ListNode = ListNode()
        self._head: ListNode | None = None
        self._size: int = 0

    def size(self):
        return self._size

    def get(self, idx: int) -> int:
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        
        curr = self._head
        for _ in range(idx):
            assert curr is not None
            curr = curr.next
        assert curr is not None
        return curr.val

    def to_array(self) -> list:
        array = []
        curr = self._head

        while curr:
            array.append(curr.val)
            curr = curr.next
        return array

    def add(self, val=0):
        if self._head is None:
            self._head = ListNode(val)
        else:
            curr = self._head
            while curr.next is not None:
                curr = curr.next
            curr.next = ListNode(val)
        self._size += 1

    def remove(self, idx: int) -> int | None:
        # 1. head is None (size is 0)
        # 2. idx out of range
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        
        # head is not None
        self._dummy.next = self._head
        prev = self._dummy
        for _ in range(idx):
            assert prev is not None
            prev = prev.next 
        assert prev is not None
        rm_tgt = prev.next
        assert rm_tgt is not None
        val = rm_tgt.val
        prev.next = rm_tgt.next
        # Update head
        self._head = self._dummy.next

        self._size -= 1
        return val

    def insert(self, idx: int, val: int):
        # Node can be insert right after the tail node
        if idx < 0 or idx > self._size:
            raise IndexError("Index out of range")

        self._dummy.next = self._head
        prev = self._dummy
        for _ in range(idx):
            assert prev is not None
            prev = prev.next
        new_node = ListNode(val)
        assert prev is not None
        new_node.next = prev.next
        prev.next = new_node
        # Update head node
        self._head = self._dummy.next
        self._size += 1


if __name__ == "__main__":
    x = MyLinkedList()
    #x.add(1)  # [1]
    #print(x.remove(0))  # [] | 1
    
    #x.add(10)
    #x.add(20)
    #x.add(30)  # [10, 20, 30]
    #print(x.remove(0))
    #print(x.remove(1))  # 20
    #print(x.remove(0))

    #x.insert(0, 10)
    #print(x.get(0))

    x.add(10)
    x.insert(0, 5)
    #print(x.to_array())
    x.insert(2, 20)
    print(x.to_array())
    
