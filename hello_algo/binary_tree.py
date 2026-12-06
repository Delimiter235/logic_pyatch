class TreeNode:
    def __init__(self, val: int = 0):
        self.val: int = val
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None

def insert(
    node: TreeNode,
    new_node: TreeNode,
    node_left: bool = True,
    new_node_left: bool = True,
):
    if node_left and new_node_left:
        new_node.left, node.left = node.left, new_node
    elif not node_left and new_node_left:
        new_node.left, node.right = node.right, new_node
    elif node_left and not new_node_left:
        new_node.right, node.left = node.left, new_node
    else:
        new_node.right, node.right = node.right, new_node


def remove(
    prev_node: TreeNode,
    left: bool = True,
    tgt_node_left: bool = True,
):
    if prev_node.left and prev_node.right:
        if left and tgt_node_left:
            prev_node.left = prev_node.left.left
        elif left and not tgt_node_left:
            prev_node.left = prev_node.left.right
        elif not left and tgt_node_left:
            prev_node.right = prev_node.right.left
        else:
            prev_node_right = prev_node.right.right
    elif prev_node.left and not prev_node.right:
        if tgt_node_left:
            prev_node.left = prev_node.left.left
        else:
            prev_node.left = prev_node.left.right
    elif not prev_node.left and prev_node.right:
        if tgt_node_left:
            prev_node.right = prev_node.right.left
        else:
            prev_node.right = prev_node.right.right
    else:
        pass


if __name__ == "__main__":
    root =\
    TreeNode(1)  # level 1
    l1, r1 =\
    TreeNode(2), TreeNode(3)  # level 2
    l2_1, r2_1, l2_2, r2_2 =\
    TreeNode(4), TreeNode(5), TreeNode(6), TreeNode(7)  # level3
    root.left, root.right = l1, r1
    l1.left, l1.right = l2_1, r2_1
    r1.left, r1.right = l2_2, r2_2
    p = TreeNode(114514)
