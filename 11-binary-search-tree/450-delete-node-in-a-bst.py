# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deleteNode(self, root, key):
        if root is None:
            return None
        if root.val<key:
            root.right=self.deleteNode(root.right,key)
        elif root.val>key:
            root.left= self.deleteNode(root.left,key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            
            current=root.right
            while current.left is not None:
                current=current.left
            root.val=current.val
            root.right = self.deleteNode(root.right, current.val)

        return root
