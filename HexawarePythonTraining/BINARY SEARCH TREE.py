class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None


def bst_insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = bst_insert(root.left, data)
    elif data > root.data:
        root.right = bst_insert(root.right, data)
    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


def bst_search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    if key < root.data:
        return bst_search(root.left, key)
    return bst_search(root.right, key)

