class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        columns = set()
        diag1 = set()
        diag2 = set()

        placement = []

        def backtrack(row):
            if row == n:
                board = []

                for col in placement:
                    row_string = ("."*col + "Q" + "."*(n-col-1))
                    board.append(row_string)

                result.append(board)
                return

            for col in range(n):
                d1 = row-col
                d2 = row+col

                if(col in columns or d1 in diag1 or d2 in diag2):
                    continue

                columns.add(col)
                diag1.add(d1)
                diag2.add(d2)
                placement.append(col)

                backtrack(row+1)

                placement.pop()
                columns.remove(col)
                diag1.remove(d1)
                diag2.remove(d2)

        backtrack(0)

        return result

                
