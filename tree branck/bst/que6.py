class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


        
def perorder(root):
    if root:
        print(root.data, end=" ")
        perorder(root.left)
        perorder(root.right)
        

root6 = node("10")
root6.left = node("5")
root6.right = node("12")
root6.left.left = node("4")
root6.left.right = node("15")


print("preorder traversal (strings):")
perorder(root6)
print("\n" )