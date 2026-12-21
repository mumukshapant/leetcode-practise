class Solution(object):
    def pathSum(self, root, t, initialize=True):
        if initialize:
            self.count = 0

        if not root:
            return self.count

        self.helper(root, t, 0)

        self.pathSum(root.left, t, False)
        self.pathSum(root.right, t, False)

        return self.count

    def helper(self, node, target, currsum):
        if not node:
            return

        currsum += node.val

        if currsum == target:
            self.count += 1

        self.helper(node.left, target, currsum)
        self.helper(node.right, target, currsum)