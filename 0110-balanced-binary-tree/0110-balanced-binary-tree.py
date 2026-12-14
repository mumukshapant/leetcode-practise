# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if not root: 
            return True 
        
        
        def iterator_findheight(root): 
            #returns height of the tree 

            if not root: 
                return 0
            
            leftheight = iterator_findheight(root.left)
            rightheight= iterator_findheight(root.right)

            if abs(rightheight-leftheight)>1 or leftheight == -1 or rightheight == -1:

                return -1 
            
            return max(leftheight, rightheight) + 1

        return iterator_findheight(root)!=-1
