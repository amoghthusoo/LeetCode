# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:

    def merge(self, root1, root2):

        root1.val += root2.val

        if(root1.left != None and root2.left != None):
            self.merge(root1.left, root2.left)

        elif(root1.left == None and root2.left != None):
            root1.left = root2.left 

        if(root1.right == None and root2.right != None):
            root1.right = root2.right

        elif(root1.right != None and root2.right != None):
            self.merge(root1.right, root2.right)



    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:

        if(root1 != None and root2 != None):
            self.merge(root1, root2)
        
        elif(root1 == None):
            return root2

        return root1