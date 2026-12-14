from collections import deque
from typing import List, Optional

# 1. Standard LeetCode TreeNode definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#2. Build Tree
def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        current = queue.popleft()

        # Assign left child
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1

        # Assign right child
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root


#being able to track the # of Levels in a BFS level-order traversal
def maxDepth(root):
    if root is None: 
        return 0 
    depth = 0 
    queue = deque([root])
    # Uses the standard level-order traversal except now it has an additional tracker. 
    while queue: 
        #At the start of each level it takes a snapshot of the current queue size and increases the depth by 1
        depth += 1
        level_size  = len(queue)
        #It will pop from the queue that exact level size amt and add more nodes to the queue
        #It knows the size of the level because it took a snapshot before starting the loop
        for _ in range(level_size):
            curr = queue.popleft()
            if curr.left: 
                queue.append(curr.left)
            if curr.right: 
                queue.append(curr.right)
    return depth
    


p = [3,9,20,None,None,15,7]
tree_p = build_tree(p)
print(maxDepth(tree_p))
