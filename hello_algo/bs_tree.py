from binary_tree import TreeNode


def recurs_search(root: TreeNode | None, val: int) -> TreeNode | None:
    if root is None:
        return None
    if val == root.val:
        #print(0)
        return root
    if val < root.val:
        #print("left")
        return recurs_search(root.left, val)
    else:
        #print("right")
        return recurs_search(root.right, val)


def search(root: TreeNode | None, val: int) -> TreeNode | None:
    curr = root
    while curr is not None:
        if curr.val == val:
            return curr
        if val < curr.val:
            curr = curr.left
        elif val > curr.val:
            curr = curr.right
    return None


def search_karhets(root: TreeNode | None, num: int) -> TreeNode | None:
    curr = root
    while curr is not None:
        if num < curr.val:
            curr = curr.left
        elif num > curr.val:
            curr = curr.right
        else:
            break
    return None


def gen_test_bst() -> TreeNode:
    #print(114)
    root = TreeNode(4)
    node1, node2 = TreeNode(2), TreeNode(6)
    node3, node4 = TreeNode(1), TreeNode(3)
    node5, node6 = TreeNode(5), TreeNode(7)
    root.left, root.right = node1, node2
    node1.left, node1.right = node3, node4
    node2.left, node2.right = node5, node6
    return root


if __name__ == "__main__":
    test_bst_root = gen_test_bst()
    tests = [4, 2, 6, 1, 3, 5, 7]
    for t in tests:
        res = recurs_search(test_bst_root, t)
        #res = search(root, t)
        #assert res is not None
        if res is None:
            print(None)
        else:
            print(res.val)
