"""
# Definition for a Node.
class Node(object):
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution(object):
    def cloneGraph(self, node):

        if not node: 
            return None 
        
        # node is the starting node , eg 1

        vis={} 

        def dfs(node): 
            if node in vis : 
                return vis[node]

            newnode = Node(node.val)
            vis[node]= newnode 

            for nei in node.neighbors: 
                #newnei = Node(nei.val)
                newnode.neighbors.append(dfs(nei))

            return newnode
        
        return dfs(node)
