from collections import deque

# 1. Standard LeetCode TreeNode definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 2. Helper function to build a binary tree from LeetCode's array format
def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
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

def isBalanced(root, depth):
    curr = root
    while curr: 
        if not curr: 
            return False
        depth= depth +1 


# i think you need to use post traversal. and somehow keep track of which layer each subtree is part of 
one = [3,9,20,None,None,15,7]
tree_one = build_tree(one)


# nodeDepth(node)
#     while currNode:

#        #check to see if it exist 
#         if not currNode: 
#             dont do the other parts  

#        #increase depth by one before we go down another level
#         depth ++; 

#         #go deeper 
#         currNode.left()
#         currNode.right()

#         #the main conditional that lets us evaluate if two subtrees are balanced 
#         If | nodedepth(current_left) - nodedepth(current_right)| < 1
#             return false 
    
#     return true 

#I am close but I need to redirect and fix some of logic. What that is... is a mystery 
#still working on it!
