class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(row, col, index, path):
            if index == len(word):
                return True

            if not (0<=row < rows and 0<=col<cols):
                return False

            if board[row][col]!= word[index]:
                return False

            if (row, col) in path:
                return False

            new_path = path + [(row, col)]

            return(dfs(row+1, col, index+1, new_path)
                or dfs(row-1, col, index+1, new_path)
                or dfs(row, col+1, index+1, new_path)
                or dfs(row, col-1, index+1, new_path))

        for row in range(rows):
            for col in range(cols):
                if dfs(row, col, 0, []):
                    return True

        return False

            
        