import random


def random_access(nums: list[int]) -> int:
    # Range of method `random.randint()` is [a, b].
    random_idx = random.randint(0, len(nums)-1)
    random_num = nums[random_idx]
    return random_num


def insert(nums: list[int], idx: int, num: int) -> None:
    for i in range(len(nums)-1, idx, -1):
        nums[i] = nums[i-1]
    nums[idx] = num


def remove(nums: list[int], idx: int) -> None:
    for i in range(idx, len(nums)-1):
        nums[i] = nums[i+1]


def traverse(nums: list[int]) -> None:
    count = 0
    for i in range(len(nums)):
        count += nums[i]
    for n in nums:
        count += n
    for i, n in enumerate(nums):
        count += nums[i]
        count += n


def find(nums: list[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


def extend(nums: list[int], enlarge: int) -> list[int]:
    res = [0] * (len(nums) + enlarge)
    for i in range(len(nums)):
        res[i] = nums[i]
    return res


if __name__ == "__main__":
    n = 3
    tests = [
        [1, 3, 4, 5],
        [223, 43, 45],
    ]

    #for batch in range(n):
    #    print(f"Batch {batch+1}:")
    #    for t in tests:
    #        print(random_access(t))

    #for i in range(len(tests)):
    #    insert(tests[i], 1, 2)
    #    print(tests[i])

    #remove(tests[0], 3)
    #print(tests[0])

    tests[0] = extend(tests[0], 3)
    print(tests[0])
