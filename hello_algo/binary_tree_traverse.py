from collections import deque


class TreeNode:
    def __init__(self, val: int=0):
        self.val: int = val
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


def level_order(root: TreeNode) -> list[int]:
    queue: deque[TreeNode] = deque()
    queue.append(root)
    res = []
    while queue:
        node: TreeNode = queue.popleft()
        res.append(node.val)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return res


def depth_first_traversal(root: TreeNode, order="pre") -> list[int]:
    def traversal(curr: TreeNode | None) -> None:
        if curr is None:
            return None
        if order == "pre":
            res.append(curr.val)
            traversal(curr.left)
            traversal(curr.right)
        elif order == "in":
            traversal(curr.left)
            res.append(curr.val)
            traversal(curr.right)
        elif order == "post":
            traversal(curr.left)
            traversal(curr.right)
            res.append(curr.val)
    res, curr = [], root
    traversal(curr)
    return res


def search(root: TreeNode, num: int) -> TreeNode | None:
    curr = root
    while curr is not None:
        if curr.val < num:
            curr = curr.right
        elif curr.val > num:
            curr = curr.left
        else:
            break
    return curr


def insert(root: TreeNode | None, num: int) -> None:
    if root is None:
        root = TreeNode(num)
        return None
    prev, curr = None, root  # depointer
    while curr:
        if curr.val == num:
            return None
        prev = curr
        


if __name__ == "__main__":
    # Initialize normal perfect binary tree
    root = TreeNode(1)
    node1, node2 = TreeNode(2), TreeNode(3)
    node3, node4 = TreeNode(4), TreeNode(5)
    node5, node6 = TreeNode(6), TreeNode(7)
    root.left, root.right = node1, node2
    node1.left, node1.right = node3, node4
    node2.left, node2.right = node5, node6

    #vals_by_level = level_order(root)
    #print(vals_by_level)

    #vals_by_depth = depth_first_traversal(root)
    #vals_by_depth_ii = depth_first_traversal(root, order="in")
    #vals_by_depth_iii = depth_first_traversal(root, order="post")
    #print(vals_by_depth, vals_by_depth_ii, vals_by_depth_iii, sep="\n")

    # Initialize BST
    bst_root = TreeNode(4)
    bst_node1, bst_node2 = TreeNode(3), TreeNode(6)
    bst_node3, bst_node4 = TreeNode(1), TreeNode(2)
    bst_node5, bst_node6 = TreeNode(5), TreeNode(7)
    bst_root.left, bst_root.right = bst_node1, bst_node2
    bst_node1.left, bst_node1.right = bst_node3, bst_node4
    bst_node2.left, bst_node2.right = bst_node5, bst_node6

    print(search(bst_root, 8))
