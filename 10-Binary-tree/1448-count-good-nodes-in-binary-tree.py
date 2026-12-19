# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):
        def theGood(node,maximum):
            if node is None:
                return 0
            
            if node.val>=maximum:
                good=1
            else:
                good=0
            maximum=max(maximum,node.val)
            left=theGood(node.left,maximum)
            right=theGood(node.right,maximum)
            return good + left + right
        return theGood(root,root.val)
        