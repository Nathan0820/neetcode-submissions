"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        oldToNew = {}
        visited = set()
                
        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)
            oldToNew[node] = Node(node.val)

            for neighbor in node.neighbors:
                dfs(neighbor)
                cloned = oldToNew[neighbor]
                oldToNew[node].neighbors.append(cloned)
        
        dfs(node)
        return oldToNew[node]