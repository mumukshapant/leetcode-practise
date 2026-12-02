# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res = []
        q = deque([root])
        while q:
            right_element = None
            level_count = len(q)
            for _ in range(level_count):
                node = q.popleft()
                if right_element == None:
                    right_element = node.val
                if node.right:
                    q.append(node.right)
                if node.left:
                    q.append(node.left)
            res.append(right_element)
        return res


        