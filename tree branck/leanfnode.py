class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None   
        
root = Node("12")
root.left = Node("11")
root.right = Node("13")


if root.left.left is None and root.left.right is None:
    print(root.left.data,  "is a leaf node")
    
if root.right.left is None and root.right.right is None:
    print(root.right.data,  "is a leaf node")