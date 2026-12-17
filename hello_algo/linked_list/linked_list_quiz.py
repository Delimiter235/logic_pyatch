class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(nums):
    dummy = ListNode(0)
    curr = dummy
    for x in nums:
        curr.next = ListNode(x)
        curr = curr.next
    return dummy.next


def print_list(head):
    vals = []
    curr = head
    while curr:
        vals.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(vals) + " -> None")


def remove_val(head: ListNode | None, target: int) -> ListNode | None:
    """ !!!BAD FUNCTION!!! """
    if not head:
        return None
    curr = head
    while curr:
        if curr.next and curr.val == target:
            curr.val = curr.next.val
            curr.next = curr.next.next
        curr = curr.next
    return head


def reverse_list(head) -> ListNode | None:
    """ !!!BAD FUNCTION!!! """
    length = 0
    ptr = head
    while ptr:
        length += 1
        ptr = ptr.next
    batch = length - 1
    for _ in range(length-1):
        prev = head
        curr = head.next
        for _ in range(batch):
            prev.val, curr.val = curr.val, prev.val
            prev = curr
            curr = curr.next
        batch -= 1
    return head


if __name__ == "__main__":
    #t1 = build_list(range(1, 5))
    #t2 = build_list(range(1, 4))
    #print_list(remove_val(t1, 3))
    #print_list(remove_val(t2, 1))
    #print_list(remove_val(t2, 99))
    #print_list(remove_val(None, 1))
    print_list(reverse_list(None))
