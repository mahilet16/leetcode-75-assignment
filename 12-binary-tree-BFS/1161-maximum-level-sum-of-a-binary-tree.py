# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxLevelSum(self, root):
        if root is None:
            return None
        maximum=root.val
        level=0
        answer=1
        queue=[root]
        while queue:
            size=len(queue)
            level+=1
            total=0
            for i in range(size):
                node=queue.pop(0)
                total+=node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if total>maximum:
                maximum=total
                answer=level
        return answer