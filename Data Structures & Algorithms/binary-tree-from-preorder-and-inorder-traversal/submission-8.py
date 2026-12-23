# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.iMap = {inorder[i]: i for i in range(len(inorder))}
        self.p, self.i = preorder, inorder
        return self.helper(0, 0, len(inorder) - 1)
    
    def helper(self, pIdx, iL, iR):
        if iL > iR:
            return None
        
        node = TreeNode(self.p[pIdx])

        iIdx = self.iMap[self.p[pIdx]]
        node.left = self.helper(pIdx + 1, iL, iIdx - 1)
        node.right = self.helper(pIdx + iIdx - iL + 1, iIdx + 1, iR)
        return node