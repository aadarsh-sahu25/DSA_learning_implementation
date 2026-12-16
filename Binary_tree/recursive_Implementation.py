
class node:
    def __init__(self,data=None):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None
    def insertion(self,data):
        newNode=node(data)
        if self.root is None:
            self.root=newNode
        else:
            temp=self.root
            while temp:
                temp2=temp
                if data==self.root.data:
                    return self.root
                elif data>temp.data:
                    temp=temp.right
                else:
                    temp=temp.left

            if data>temp2.data:
                temp2.right=newNode
            else:
                temp2.left=newNode
        return self.root
    def successor(self,temp):
        while temp.left:
            temp=temp.left
        return temp.data


    def deletion(self,root,data):
        if root is None:
            return None
        
        if data>root.data:
            root.right=self.deletion(root.right,data)
        elif data<root.data:
            root.left=self.deletion(root.left,data)

        else: #found
            if root.left is None and root.right is None:
                return None
            elif root.left is None or root.right is None:
                return root.left if root.left else root.right
            else:
                succesrData=self.successor(root.right)
                root.data=succesrData
                root.right=self.deletion(root.right,succesrData)
        return root


    def preorder(self,root):
        if root:
            print(root.data,end=' ')
            self.preorder(root.left)
            self.preorder(root.right)

    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=' ')
            self.inorder(root.right)

    def postorder(self,root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=' ')


bst=BST()
bst.root=bst.insertion(24)
bst.root=bst.insertion(17)
bst.root=bst.insertion(-7)
bst.root=bst.insertion(88)
bst.root=bst.insertion(56)
bst.root=bst.insertion(27)
bst.root=bst.insertion(100)
print('ascending form of tree elements:- ',end='')
bst.inorder(bst.root)
print()
bst.root=bst.deletion(bst.root,-7)
print('ascending form of tree elements:- ',end='')
bst.inorder(bst.root)
print()
bst.root=bst.insertion(25)
print('preorder:',end=' ')
bst.preorder(bst.root)
print()
print('postorder:',end=' ')
bst.postorder(bst.root)
print()
