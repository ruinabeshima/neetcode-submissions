"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None: 
            return None

        mapping = {}

        def create(node): 
            new_node = Node(node.val)
            mapping[node] = new_node
            for neighbor in node.neighbors: 
                if neighbor not in mapping: 
                    create(neighbor)
                new_node.neighbors.append(mapping[neighbor])
                    
        create(node)
        return mapping[node]



