# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # node -> node.left -> node.right, recursively
        
        # base case 
        # if both trees are empty that are the same, so True.
        if not p and not q:
            return True
        # if one is Null and another has a 1 node atleast, then False.
        if not p or not q:
            return False
        # if a node is not equal to another node we are comparing then return false.
        if p.val != q.val:
            return False
        # code + recursive 
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right,q.right)
