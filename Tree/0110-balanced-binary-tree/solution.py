class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return (self.Height(root) >= 0) 

    def Height(self, root):
        if root is None:
            return 0
        lh, rh = self.Height(root.left), self.Height(root.right)
        if lh < 0 or rh < 0 or abs(lh - rh) > 1:
            return -1
        return max(lh, rh)+1
