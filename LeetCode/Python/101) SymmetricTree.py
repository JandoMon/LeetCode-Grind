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


#Create a stack of the left side and a stack on the right side. Use preorder(Root--> Left --> Right) to traverse the two sides. 
#Use two seperate stacks for now until logic is right and then combine into one stack for better memory efficiency 
def isSymmetric( root):
    result = []
    curr_left = curr_right = root
    stack_left = [root.left]
    stack_right = [root.right]
    

    while stack_left and stack_right:
        left = stack_left.pop()
        right = stack_right.pop()

        if left is None and right is None: 
            continue
        if left is None or right is None or left.val != right.val: 
                return False
        if(left.val != right.val):
                return False 

        #Left Tree
        stack_left.append(left.right)
        stack_left.append(left.left)
        #Right Tree
        stack_right.append(right.left)
        stack_right.append(right.right)

    if stack_left or stack_right:
        return False

    return True

p = [1,2,2,3,4,4,3]
p2 = [1,2,2,None,3,None,3]
tree_p = build_tree(p)
print(isSymmetric(tree_p))

# OpenGL for programmable shaders and others 
