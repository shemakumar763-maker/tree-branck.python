class node:
    def __init__ (self, data):
        self.data = data
        self.left = None
        self.right = None
        
def count_leaves(root):
    if root is None:
        return 0
    
    if root.left is None and root.right is None:
        return 1
    
    return count_leaves(root.left) + count_leaves(root.right)
        
root = node("A")
root.left = node("B")
root.right = node("C")
root.left.left = node("D")
root.left.right = node("E")
root.right.left = node("F")
root.right.right = node("G")        
        
print("leaf nodes:", count_leaves(root))