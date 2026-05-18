class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


# Helper function to insert a new node in BST
def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


# --- TASK 1: Finding the smallest value ---
def find_min_value(root):
    if root is None:
        return None  # If the tree is empty
    
    current = root
    # In a BST, the smallest value is always located in the leftmost node
    while current.left is not None:
        current = current.left
        
    return current.val


# --- TASK 2: Finding the sum of all values ---
def total_sum(root):
    if root is None:
        return 0
    
    # Recursively add the value of the current node, left, and right subtrees
    return root.val + total_sum(root.left) + total_sum(root.right)


if __name__ == "__main__":

# Building a tree for the test
#         20
#       /    \
#      10     30
#     /  \   /  \
#    5   15 25  35

  root = Node(20)
  inputs = [10, 30, 5, 15, 25, 35]
  for item in inputs:
      insert(root, item)

  # Testing Task 1
  min_val = find_min_value(root)
  print(f"Task 1 -> Minimum value in the tree: {min_val}")  # Expected: 5

  # Testing Task 2
  tree_total = total_sum(root)
  print(f"Task 2 -> Sum of all values in the tree: {tree_total}")  # Expected: 140