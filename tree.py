#binary tree
class TreeNode:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


root = TreeNode(10)

root.left = TreeNode(20)
root.right = TreeNode(30)

root.left.left = TreeNode(40)
root.left.right = TreeNode(50)

print(root.data)             # 10
print(root.left.data)        # 20
print(root.right.data)       # 30
print(root.left.left.data)   # 40
print(root.left.right.data)  # 50