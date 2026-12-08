from collections import deque

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


    ## Depth First Search (DFS) having preorder, inorder, and postorder
    def preorder(self, node):
        if not node:
            return
        print(f"Pre-order -> {node.value}")
        self.preorder(node.left)
        self.preorder(node.right)

    def inorder(self, node):
        if not node:
            return
        self.inorder(node.left)
        print(f"In-order -> {node.value}")
        self.inorder(node.right)

    def postorder(self, node):
        if not node:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(f"Post-order -> {node.value}")

    def levelorder(self, node):
        print(node.value)
        res = []
        queue = deque([])
        queue.append(node)
        while len(queue) != 0:
            e = queue.popleft()
            print(queue, e.value)
            res.append(e.value)
            if not e.left:
                queue.append(e.left)
            if not e.right:
                queue.append(e.right)
        return res



    # def buildtree(self, root):
    #     left = self.left
    #     right = self.right


drink = Node("drink")
hot = Node("hot")
cold = Node("cold")
coffee = Node("coffee")
cola = Node("cola")
fanta = Node("fanta")

drink.left = hot
drink.right = cold

hot.right = coffee

cold.right = cola
cold.left = fanta

# drink.preorder(drink)
# drink.inorder(drink)
# drink.postorder(drinkw)

levelorder=drink.levelorder(hot)
print(levelorder)

# print(drink.value, drink.left, drink.right)
# print(hot.value, hot.left, hot.right)
# print(cold.value, cold.left, cold.right)
# print(coffee.value, coffee.left, coffee.right)
# print(cola.value, cola.left, cola.right)
# print(fanta.value, fanta.left, fanta.right)


