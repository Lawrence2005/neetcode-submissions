# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        self.helper(root, -float('inf'))
        return self.count
    
    def helper(self, root, largest):
        if not root:
            return
        
        if root.val >= largest:
            self.count += 1
        
        largest = max(largest, root.val)
        self.helper(root.left, largest)
        self.helper(root.right, largest)
        return