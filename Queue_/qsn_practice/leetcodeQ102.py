# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.que=[]
    def enque(self,root):
        if root.left:
            self.que.append(root.left)
        if root.right:
            self.que.append(root.right)

    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        final_list=[]
        if root is None:
            return final_list
        self.que.append(root)
        
        while self.que:
            size=len(self.que)
            temp=[]
            for i in range(size):
                node=self.que.pop(0)
                temp.append(node.val)
                self.enque(node)
            final_list.append(temp)
        return final_list
