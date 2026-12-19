# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        
        checker = True
        def check(root1, root2):
            nonlocal checker
            
            if root1 is None and root2 is None:
                return
            if root1 is None or root2 is None:
                checker=False
                return

            
            val1 = root1.val
            val2 = root2.val
            if val1 != val2:
                checker = False
            l=check(root1.left,root2.left)
            r=check(root1.right, root2.right)
        
        check(p,q)
        return checker

            
            