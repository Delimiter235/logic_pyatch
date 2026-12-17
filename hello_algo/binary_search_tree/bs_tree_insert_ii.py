from binary_tree import TreeNode
from bs_tree import gen_test_bst
from binary_tree_search import traverse_by_breadth, print_node


def insert_after_bst(root: TreeNode | None, val: int) -> TreeNode:
    if root is None:
        return TreeNode(val)

    assert root is not None
    prev = None
    curr = root
    state = 0
    while curr:
        if curr.val == val:
            return root  # do nothing
        prev = curr
        if val < curr.val:
            curr = curr.left
            state = 0
        else:
            curr = curr.right
            state = 1
    new_node = TreeNode(val)
    assert prev is not None
    if state:
        prev.right = new_node
    else:
        prev.left = new_node
    return root


def print_by_bfs(root):
    print(traverse_by_breadth(root))


if __name__ == "__main__":
    test_bst_root = gen_test_bst()
    test_bst_root_ii = gen_test_bst()
   
    #print_by_bfs(insert_after_bst(None, 1))
    node = insert_after_bst(None, 1)
    print(node.val)
    print_by_bfs(insert_after_bst(test_bst_root, 1))
    print_by_bfs(insert_after_bst(test_bst_root_ii, 9))
