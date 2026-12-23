# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.p, self.i = preorder, inorder
        self.iMap = {inorder[i]: i for i in range(len(inorder))}
        return self.helper(0, 0, len(inorder) - 1)
    
    def helper(self, pIdx, iLeft, iRight):
        if iLeft > iRight:
            return None
        
        node = TreeNode(self.p[pIdx])

        idx = self.iMap[self.p[pIdx]]
        node.left = self.helper(pIdx + 1, iLeft, idx - 1)
        node.right = self.helper(pIdx + 1 + idx - iLeft, idx + 1, iRight)
        return node