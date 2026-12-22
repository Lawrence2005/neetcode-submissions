# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        largest = -float('inf')
        return self.helper(root, largest)
    
    def helper(self, root, largest):
        if not root:
            return 0
        
        largest = max(largest, root.val)
        left = self.helper(root.left, largest)
        right = self.helper(root.right, largest)
        if root.val >= largest:
            return 1 + left + right
        return left + right