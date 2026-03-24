from binary_tree import BinaryTree
from avl_tree import AVLTree
from traversals import bfs, preorder, inorder, postorder


def main():
    lines = []

    lines.append("1. Проверка BinaryTree")
    tree = BinaryTree()
    values = [10, 5, 15, 3, 7, 12, 18]

    for value in values:
        tree.insert(value)

    lines.append(f"Добавлены элементы: {values}")
    lines.append(f"Поиск 7: {tree.search(7)}")
    lines.append(f"Поиск 20: {tree.search(20)}")
    lines.append("")

    lines.append("2. Обход дерева в ширину (BFS)")
    lines.append(f"BFS: {bfs(tree.root)}")
    lines.append("")

    lines.append("3. Обходы дерева в глубину (DFS)")
    lines.append(f"Preorder: {preorder(tree.root)}")
    lines.append(f"Inorder: {inorder(tree.root)}")
    lines.append(f"Postorder: {postorder(tree.root)}")
    lines.append("")

    lines.append("4. Проверка AVLTree")
    avl = AVLTree()
    avl_values = [30, 20, 10, 25, 40, 50, 5]

    for value in avl_values:
        avl.insert(value)

    lines.append(f"Добавлены элементы в AVLTree: {avl_values}")
    lines.append(f"BFS AVLTree: {bfs(avl.root)}")
    lines.append(f"Inorder AVLTree: {inorder(avl.root)}")
    lines.append(f"Поиск 25: {avl.search(25)}")
    lines.append(f"Поиск 100: {avl.search(100)}")
    lines.append("")

    lines.append("5. Вывод")
    lines.append("BinaryTree выполняет вставку и поиск элементов.")
    lines.append("BFS и DFS показывают разные способы обхода дерева.")
    lines.append("AVLTree автоматически балансирует дерево после вставки.")

    result_text = "\n".join(lines)

    with open("results.txt", "w", encoding="utf-8") as file:
        file.write(result_text)

    print(result_text)


if __name__ == "__main__":
    main()
