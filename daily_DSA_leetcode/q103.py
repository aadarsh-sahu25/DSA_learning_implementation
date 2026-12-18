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


    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        final_list=[]
        if root is None:
            return final_list
        self.que.append(root)
        i=1
        while self.que:
            size=len(self.que)
            temp=[]
            for j in range(size):
                node=self.que.pop(0)
                temp.append(node.val)
                self.enque(node)
            if i%2==0:
                temp=temp[::-1]
            i+=1
            final_list.append(temp)
        return final_list
