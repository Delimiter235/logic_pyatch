def for_iteration(n: int) -> int:
    """ Basic for loop """
    i = 1
    for i in range(1, n+1):
        i += 1
    return i


def while_loop(n: int) -> int:
    """
    While loop for calculating 1+2+...+n.
    """
    res = 0
    i = 1
    while i <= n:
        res += i
        i += 1
    return res


def while_loop_ii(n: int) -> int:
    """
    While loop for calculating 1+4+10+....
    """
    res = 0
    i = 1
    while i <= n:
        res += i
        i += 1
        i *= 2
    return res


def nested_for_loop(n: int) -> str:
    """ Nested for loop """
    res = ""
    for i in range(1, n+1):
        for j in range(1, n+1):
            res += f"({i}, {j})"
    return res


if __name__ == "__main__":
    num = int(input("Please enter a num: "))
    #print(for_iteration(num))
    #print(while_loop(num))
    #print(while_loop_ii(num))
    print(nested_for_loop(num))
