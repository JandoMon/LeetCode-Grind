from collections import deque
from typing import List, Optional

# 1. Standard LeetCode TreeNode definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#Process. at every insertion choose the midpoint of that range so that it is as evenly diveded as possible
#turn the array into a height balanced search trees
def SortedArrayToBST(nums):
    #base case
    if(len(nums) < 1):
        return None
    #recursive stack   
    stack = []
    #initial Values 
    left =  0 
    right = len(nums) - 1
    midpoint = len(nums)//2 
    root = TreeNode(nums[midpoint])

    #seed the Stack with left and right child of the root
    stack.append((root, left, midpoint-1 , True))
    stack.append((root, midpoint+1,right, False ))

    while stack: 
        #pop a node and unpack variables
        currInd = stack.pop()
        parent, left, right, is_left = currInd

        if left <= right:
            #Build the child
            mid = (left + right) //2 
            currNode = TreeNode(nums[mid])

            #assign it to the parent
            if is_left:
                parent.left = currNode
            else:
                parent.right = currNode

            #left child
            stack.append((currNode, left, mid-1, True))
            #right child 
            stack.append((currNode, mid+1, right, False))
    return root

nums = [-10,-3,0,5,9]
print(SortedArrayToBST(nums))


