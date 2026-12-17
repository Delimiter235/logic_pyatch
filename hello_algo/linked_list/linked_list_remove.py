from linked_list import ListNode


def remove(head: ListNode | None, tgt_val: int) -> ListNode | None:
    """
    1. tgt is head, head is None
    2. tgt is head, head is not None
    3. tgt is normal node
    4. tgt is tail
    """
    if head is None:
        return None
    if head.val == tgt_val:
        return head.next

    # Condition 1 and 2 is excluded
    prev, curr = head, head.next  # Crucial change
    while curr is not None:
        if curr.val == tgt_val:
            prev.next = curr.next
            return head 
        prev = curr
        curr = curr.next
    return head


def remove_by_dummy(head: ListNode | None, tgt_val: int) -> ListNode | None:
    dummy = ListNode(0)
    dummy.next = head

    prev, curr = dummy, head
    while curr is not None:
        if curr.val == tgt_val:
            prev.next = curr.next
            return dummy.next
        prev = curr
        curr = curr.next
    return dummy.next


if __name__ == "__main__":
    # Initialize a linked list
    a = ListNode(1)
    b = ListNode(2)
    c = ListNode(3)
    a.next = b
    b.next = c
   
    new_head = remove_by_dummy(a, 1)
    assert new_head is not None
    print(new_head.val)
