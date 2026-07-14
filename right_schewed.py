class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


root = TreeNode(1)

root.right = TreeNode(2)
root.right.right = TreeNode(3)
root.right.right.right = TreeNode(4)