def array_reverse(nums: list) -> list:
    res = []
    for _ in range(len(nums)):
        res.append(nums.pop())
    return res


def array_reverse_ii(nums: list) -> list:
    stk = []
    for i in range(len(nums)//2):
        j = -1 - i
        stk.append(nums[i])
        nums[i] = nums[j]
        nums[j] = stk.pop()
    return nums


def array_reverse_iii(nums: list) -> list:
    return [nums.pop() for _ in range(len(nums))]


def fib(n: int) -> int:
    i, j = 0, 1
    for _ in range(n):
        i, j = j, i + j
    return i


if __name__ == "__main__":
    tests = [
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4],
    ]
    #for t in tests:
        #print(array_reverse(t))
        #print(array_reverse_ii(t))
        #print(array_reverse_iii(t))
    print(fib(5), fib(8))

