class ListNode:
    """ Node class for linked list """

    def __init__(self, val: int):
        self.val: int = val
        self.next: ListNode | None = None


class DuoListNode:

    def __init__(self, val: int):
        self.val: int = val
        self.next: DuoListNode | None = None
        self.prev: DuoListNode | None = None


def insert(node: ListNode, new_node: ListNode) -> None:
    next_node = node.next
    node.next = new_node
    new_node.next = next_node


def remove_next_node(cur_node: ListNode) -> None:
    if not cur_node.next:
        return None
    #cur_node.next = cur_node.next.next
    tgt_node = cur_node.next
    next_node = tgt_node.next
    cur_node.next = next_node


def access(node: ListNode | None, i: int) -> ListNode | None:
    for _ in range(i):
        if not node:
            return None
        node = node.next
    return node


def find(node: ListNode | None, tgt_val: int) -> int:
    idx = 0
    while node:
        if node.val == tgt_val:
            return idx
        node = node.next
        idx += 1
    return -1


if __name__ == "__main__":
    # Initalize linked list 1 -> 3 -> 2 -> 5 -> 4 -> None
    #n0 = ListNode(1)
    #n1 = ListNode(3)
    #n2 = ListNode(2)
    #n3 = ListNode(5)
    #n4 = ListNode(4)
    #n0.next = n1
    #n1.next = n2
    #n2.next = n3
    #n3.next = n4

    # Initalize doubly linked list
    #         0 -> 1 -> 2 -> 3 -> 4 -> None
    # None <- 1 <- 3 <- 2 <- 5 <- 4 
    n0 = DuoListNode(1)
    n1 = DuoListNode(3)
    n2 = DuoListNode(2)
    n3 = DuoListNode(5)
    n4 = DuoListNode(4)
    n0.next, n0.prev = n1, None
    n1.next, n1.prev = n2, n0
    n2.next, n2.prev = n3, n1
    n3.next, n3.prev = n4, n2
    n4.next, n4.prev = None, n3
