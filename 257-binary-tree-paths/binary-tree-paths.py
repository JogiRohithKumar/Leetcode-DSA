# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        result = []
        path = []

        
        def dfs(node):
            if node is None:
                return 

            path.append(node.val)  

            if node.left is None and node.right is None:
                result.append("->".join(map(str,path)))
                path.pop()
                return 

            if node.left:
                dfs(node.left)
            if node.right:
                dfs(node.right)

            path.pop()

        dfs(root)

        return result