class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        firstRow = False
        firstColumn = False

        for row in range(len(matrix)):
            for col in range(len(matrix[0])):

                if(matrix[row][col] == 0):
                    if row == 0:
                        firstRow = True

                    if col == 0:
                        firstColumn = True

                    matrix[row][0] = 0
                    matrix[0][col] = 0

        for row in range(1, len(matrix)):
            for col in range(1, len(matrix[0])):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        if firstRow:
            for col in range(len(matrix[0])):
                matrix[0][col] = 0

        if firstColumn:
            for row in range(len(matrix)):
                matrix[row][0] = 0 