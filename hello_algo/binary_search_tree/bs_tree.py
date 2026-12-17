class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None
    

def search(root: TreeNode | None, val: int) -> TreeNode | None:
    if root is None:
        return
    
    curr = root
    while curr:
        if val == curr.val:
            break
        elif val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return curr


def search_depointer(root: TreeNode | None, val: int):
    if root is None:
        return
    
    prev, curr = None, root
    while curr:
        if val == curr.val:
            break
        prev = curr
        if val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return curr
