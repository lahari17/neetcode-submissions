class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for word in words:
            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.word = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(row, col, curr):

            if(row<0 or row>=rows or col<0 or col>=cols):
                return
            
            char = board[row][col]

            if char not in curr.children:
                return

            node = curr.children[char]

            if node.word is not None:
                result.append(node.word)

                node.word = None

            board[row][col] = "#"

            dfs(row+1, col, node)
            dfs(row-1, col, node)
            dfs(row, col+1, node)
            dfs(row, col-1, node)

            board[row][col] = char

        for row in range(rows):
            for col in range(cols):
                dfs(row, col, root)

        return result

            


        