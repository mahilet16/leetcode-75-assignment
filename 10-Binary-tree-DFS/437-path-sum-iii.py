# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def pathSum(self, root, targetSum):

        def count_from_node(node, current_sum):
            if node is None:
                return 0

            current_sum += node.val

            count = 0
            if current_sum == targetSum:
                count += 1

            count += count_from_node(node.left, current_sum)
            count += count_from_node(node.right, current_sum)

            return count

        if root is None:
            return 0

        return (count_from_node(root, 0)
                + self.pathSum(root.left, targetSum)
                + self.pathSum(root.right, targetSum))   