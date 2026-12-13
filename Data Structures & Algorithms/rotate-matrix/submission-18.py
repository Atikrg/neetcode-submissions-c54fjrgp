class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        

        for row in range(len(matrix)):
            for col in range(row + 1, len(matrix[0])):
                matrix[row][col], matrix[col][row] = matrix[col][row] ,matrix[row][col]

    
        for row in matrix:
            self.reverse(row, matrix)
    

    def reverse(self, row, matrix):

        left = 0
        right = len(matrix[0]) - 1

        while left <= right:
            row[left], row[right] = row[right], row[left]
            left+=1
            right-=1