class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None


class ArrayBinaryTree:
    """ Array representation of binary tree """
    
    def __init__(self, arr: list[int] | list[int | None]):
        self._tree = list(arr)

    def size(self) -> int:
        return len(self._tree)

    def get_left_idx(self, idx: int) -> int:
        return idx * 2 + 1

    def get_right_idx(self, idx: int) -> int:
        return idx * 2 + 2

    def get_parent_idx(self, idx: int) -> int:
        return (idx - 1) // 2

    def level_order(self) -> list[int] | None:
        self.res = []
        for i in range(self.size()):
            self.res.append(self.val(i))
        return self.res

    def val(self, idx: int) -> int | None:
        if idx < 0 or idx >= self.size():
            return
        return self._tree[idx]

    def dfs(self, idx: int, order: str):
        if self.val(idx) is None:
            return

        if order == "pre":
            self.res.append(self.val(idx))
        self.dfs(self.get_left_idx(idx), order)
        if order == "in":
            self.res.append(self.val(idx))
        self.dfs(self.get_right_idx(idx), order)
        if order == "post":
            self.res.append(self.val(idx))

    def pre_order(self) -> list[int] | None:
        if self._tree is None:
            return
        self.res = []
        self.dfs(0, "pre")
        return self.res

    def in_order(self) -> list[int] | None:
        if self._tree is None:
            return
        self.res = []
        self.dfs(0, "in")
        return self.res

    def post_order(self) -> list[int] | None:
        if self._tree is None:
            return
        self.res = []
        self.dfs(0, "post")
        return self.res


if __name__ == "__main__":
    tests = [
        [1, 2, 3, 4, None, None, None],
    ]

    for t in tests:
        x = ArrayBinaryTree(t)
        print(x.pre_order())
        print(x.in_order())
        print(x.post_order())
        
