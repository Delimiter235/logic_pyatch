from collections import deque
from bs_tree import TreeNode



def insert(root: TreeNode | None, num: int) -> None:
    """
    1. Root is None
    2. Insert before root
    3. Insert after root but before leaf
    4. Insert after leaf 
    """
    if root is None:
        root = TreeNode(num)
        return None

    prev, curr = None, root
    while curr:
        if curr.val == num:
            return None
        prev = curr
        if curr.val > num:
            curr = curr.left
        else:
            curr = curr.right
    
    assert prev is not None
    node = TreeNode(num)
    if prev.val > num:
        #prev.left = node
        pass  # to-fix
    else:
        #prev.right = node
        pass  # to-fix
