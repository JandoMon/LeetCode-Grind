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

#Idea we have a left and right tree pointer and that will traverse and compare. If at any point they do not match then they will 
#     """
#     :type root: Optional[TreeNode]
#     :rtype: bool
#     """
#something is not working ?


#Use BFS(Level Order and grab the left and right node. When it comes to time to pop the values. pop two at a time. If they match then you continue)
def isSymmetric(root):
    if not root:
        return False
    if not root.right and not root.left : 
        return False
    
    deque = [root.right, root.left]
    deque_Val = [root.right.val, root.left.val]
    while deque:
        node_Left = deque.popleft()
        node_right = deque.popright()
        if node_Left.val != node_right: 
            return False
        if node_Left.left
        
 
    return True 
        

p = [1,2,2,3,4,4,3]
p2 = [1,2,2,None,3,None,3]
tree_p = build_tree(p2)
print(isSymmetric(tree_p))

# I bought something so expensive
# I studied more about binary search trees
# LeetCode Preminum has been unlocked 
# OpenGL for programmable shaders and others 
# binary trees are my bane of existence
#I will do work tmr no matter wut i worked on myself
#I did some work

