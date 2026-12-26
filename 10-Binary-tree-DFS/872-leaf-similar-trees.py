# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def leafSimilar(self, root1, root2):
        def get_leaves(node,leaves):

            if node is None:
                return
            if node.left is None and node.right is None:
                leaves.append(node.val)
                return
            get_leaves(node.left, leaves)
            get_leaves(node.right, leaves)
        tree1=[]
        tree2=[]
      
        get_leaves(root1, tree1)
        get_leaves(root2, tree2)

        return tree1 == tree2
       


        