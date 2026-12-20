# Python 1: Validate a Sudoku Board
def is_valid_sudoku(board):

    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            num = board[r][c]

            if num == ".":
                continue

            box = (r // 3) * 3 + (c // 3)

            if (num in rows[r] or
                num in cols[c] or
                num in boxes[box]):
                return False

            rows[r].add(num)
            cols[c].add(num)
            boxes[box].add(num)

    return True


# Implement a Trie (Prefix Tree)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    def search(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                return False

            node = node.children[char]

        return node.is_end

    def startsWith(self, prefix):
        node = self.root

        for char in prefix:
            if char not in node.children:
                return False

            node = node.children[char]

        return True


trie = Trie()
trie.insert("apple")

print(trie.search("apple"))     # True
print(trie.search("app"))       # False
print(trie.startsWith("app"))   # True
