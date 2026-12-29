# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def validate(self,root,maxi,mini):
        if root is None:
            return True
        if root.val<=mini or root.val>=maxi:
            return False
        leftbool=self.validate(root.left,root.val,mini)
        rightbool=self.validate(root.right,maxi,root.val)

        return leftbool and rightbool
    def isValidBST(self, root: TreeNode | None) -> bool:
    
        return self.validate(root,float('inf'),float('-inf'))
