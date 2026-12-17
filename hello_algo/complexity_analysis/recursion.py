def recur(n: int) -> int:
    """ Recursion """
    if n == 1:
        return 1
    res = recur(n-1)
    return n + res


def fib_iter(n: int) -> tuple:
    """ 
    Return the No.n number of a Fibonacci sequence.
    """
    seque = []
    count = 0
    i, j = 0, 1
    while count < n:
        seque.append(i)
        count += 1
        i, j = j, i+j
    return seque, seque[n-1]


def fib_recur(n: int) -> int:
    """ Discription """
    if n == 1 or n == 2:
        return n - 1
    # res = fib_recur(n-1) + fib_recur(n-2)
    # return res
    return fib_recur(n-1) + fib_recur(n-2)


def sim_recur_iter(n: int) -> int:
    """
    Simulate recursion by iteration.
    """
    stk, res = [], 0
    for i in range(n, 0, -1):
        stk.append(i)
    while stk:
        res += stk.pop()
    return res


if __name__ == "__main__":
    num: int = int(input("Please enter a num: "))
    #print(recur(num))
    #print(fib_iter(num))
    #print(fib_recur(num))
    print(sim_recur_iter(num))
