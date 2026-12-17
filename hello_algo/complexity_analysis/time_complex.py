def cell_div(n: int) -> int:
    """
    Index O(2^n) 
    Get the number of division actions.
    """
    count, base = 0, 1
    for _ in range(n):
        for _ in range(base):
            count += 1
        base *= 2
    return count


def cell_div_rec(n: int) -> int:
    """ Same as function `cell_div`. """
    if n == 1:
        return 1
    return cell_div_rec(n-1) + cell_div_rec(n-1) + 1


if __name__ == "__main__":
    num = int(input("Please enter a number: "))
    #print(cell_div(num))
    print(cell_div_rec(num))
