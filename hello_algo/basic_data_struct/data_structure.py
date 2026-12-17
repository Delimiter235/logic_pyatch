def hamming_weight(n: int) -> int:
    """
    Calculate how many 1 in binary n.
    Its time complexity is O(log n), space complexity is O(1).
    """
    count = 0
    while n > 0:
        if n % 2 == 1:
            count += 1
        n //= 2
    return count


def hamming_weight_ii(n: int) -> int:
    count = 0
    while n:
        if n & 1:
            count += 1
        n >>= 1
    return count


def hamming_weight_karhets(n: int) -> int:
    res = 0
    while n:
        res += n & 1
        n >>= 1
    return res


def hamming_weight_iii(n: int) -> int:
    """
    Its time complexity is O(M) when the number of 1 is assume as M, good job.
    """
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


if __name__ == "__main__":
    tests = [7, 15, 31, 63]
    for t in tests:
        #print(hamming_weight(t))
        #print(hamming_weight_ii(t))
        print(hamming_weight_iii(t))
