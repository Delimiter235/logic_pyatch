from linked_list import ListNode


def insert(head: ListNode | None, idx: int, val: int) -> ListNode | None:
    dummy = ListNode(0)
    dummy.next = head

    prev, curr = dummy, head
    idx_count = 0

    while curr:
        if idx_count == idx:
            new_node = ListNode(val)
            new_node.next = curr
            prev.next = new_node
            return dummy.next
        idx_count += 1
        prev = curr
        curr = curr.next
    prev.next = ListNode(val)
    return dummy.next


def insert_by_idx(
        head: ListNode | None,
        idx: int, val: int
) -> ListNode | None:
    """
    1. Head is None
    2. Insert infont of head
    3. Insert after head and infont of tail
    4. Insert after tail 
    """
    if head is None:
        return ListNode(val)
    if idx == 0:
        new_head = ListNode(val)
        print("New head generated")
        new_head.next = head
        return new_head
    prev, curr = head, head.next
    assert curr is not None
    count = 0
    new_node = ListNode(val)
    # idx = 1, 2, ..., n
    while curr.next:
        count += 1
        if idx == count:
            new_node.next = curr
            prev.next = new_node
            return head
        prev = curr
        curr = curr.next
    curr.next = new_node
    return head


def generate_test_head() -> ListNode:
    head = ListNode(0)
    node1, node2 = ListNode(1), ListNode(2)
    head.next, node1.next = node1, node2
    return head


def print_linked_list(head: ListNode | None) -> None:
    curr, lst = head, []
    #print(1)
    while curr:
        lst.append(curr.val)
        curr = curr.next
    print(lst)


if __name__ == "__main__":
    tests = [generate_test_head() for _ in range(2)]
    test = generate_test_head()
 
    #insert_by_idx(tests[0], 1, 9)
    #insert_by_idx(tests[1], 3, 9) 
    #no_head = insert_by_idx(None, 0, 9)
    #new_test = insert_by_idx(test, 0, 9)
    insert(tests[0], 1, 9)
    insert(tests[1], 3, 9)
    no_head = insert(None, 0, 9)
    new_test = insert(test, 0, 9)
    

    for t in tests:
        print_linked_list(t)
    print_linked_list(no_head)
    print_linked_list(new_test)
