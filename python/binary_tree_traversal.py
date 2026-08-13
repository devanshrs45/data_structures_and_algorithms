

def preorder(internal_node):
    if internal_node is None:
        return None

    visit(internal_node)
    preorder(internal_node.left_child())
    preorder(internal_node.right_child())


def postorder(internal_node):
    if internal_node is None:
        return None
    
    postorder(internal_node.left_child())
    postorder(internal_node.right_child())
    visit(internal_node)


def inorder(internal_node):
    if internal_node is None:
        return None
    
    inorder(internal_node.left_child())
    visit(internal_node)
    inorder(internal_node.right_child())


def search_tree_Recursive(tree, val):
    temp = tree.root()
    if temp is None:
        return None

    if val == temp.value():
        return temp

    if val < temp.value():
        return search_tree_Recursive(temp.left(), val)

    return search_tree_Recursive(temp.right(), val)


def deletion(tree, element):
    if (element.left() is None) or (element.right() is None):
        pass