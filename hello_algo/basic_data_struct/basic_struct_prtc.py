class ListNode:
    def __init__(self, val=0, next=None):
        self.val: int = val
        self.next: ListNode | None = next

def array_plus_one(digits: list) -> list:
    curr = len(digits) - 1
    while curr + 1:
        if digits[curr] < 9:
            digits[curr] += 1
            return digits
        else:
            digits[curr] = 0
        curr -= 1
    else:
        new_digits = [1] + digits
        return new_digits


def pythonic_array_plus_one(digits: list) -> list:
    """ Bad fuc """
    temp = digits.copy()
    lst = []
    for i in range(len(temp)):
        temp[i] = str(temp[i])
    num = int(''.join(temp)) + 1
    for _ in range(len(str(num))):
        lst.append(num%10)
        num //= 10
    lst.reverse()
    return lst 


def plus_one(digits: list[int]) -> list[int]:
    for i in range(len(digits)-1, -1, -1):
        if digits[i] != 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


def reverse(head: ListNode | None) -> ListNode | None:
    prev, curr = None, head
    while curr:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp
    return prev


if __name__ == "__main__":
    tests = [
        [1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 9],
        [1, 9, 9],
        [9],
        [9, 9],
        [9, 9, 9],
        [0],
        [4,3,2,1],
    ]
    #for t in tests:
        #print(array_plus_one(t))
        #print(pythonic_array_plus_one(t))
        #print(plus_one(t))

    # Initialize ListNodes
    n1 = ListNode(1)
    n2 = ListNode(2)
    n3 = ListNode(3)
    n4 = ListNode(4)
    n5 = ListNode(5)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n5

    reverse(n1)
    print(f"{n1.next}\n{n5.next}")
    print(f"{n2.next.val}, {n3.next.val}, {n4.next.val}")
