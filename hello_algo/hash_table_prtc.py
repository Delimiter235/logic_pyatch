from collections import defaultdict


def is_compose_same(s: str, t: str) -> bool:
    """
    Time complexity: O(n+m)
    Space complexity: O(1),
    because of the limit of classification num of string in ASCII
    """
    if len(s) != len(t):
        return False
    hash_table = dict[str, int]()
    for char in s:
        if char in hash_table:
            hash_table[char] += 1
        else:
            hash_table[char] = 1
    for char in t:
        if char in hash_table:
            hash_table[char] -= 1
    for v in hash_table.values():
        if v:
            return False
    return True


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    hash_tab = defaultdict(int)
    for c in s:
        hash_tab[c] += 1
    for c in t:
        hash_tab[c] -= 1
    for v in hash_tab.values():
        if v:
            return False
    return True


def mystery_sol(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)


if __name__ == "__main__":
    tests = {
        "anagram": "nagaram",
        "rat": "car",
        "aacc": "ccac",
    }
    for s, t in tests.items():
        #print(is_compose_same(s, t))
        #print(is_anagram(s, t))
        print(mystery_sol(s, t))
