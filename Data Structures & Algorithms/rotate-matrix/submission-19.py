class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        for row in range(len(matrix) - 1):
            for col in range(row + 1, len(matrix[0])):

                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

        print(matrix)
        for row in matrix:
            self.reverse(matrix, row)
    
    def reverse(self, matrix,row):


        left, right = 0, len(matrix[0])-1

        while left <= right:
            row[left], row[right] = row[right], row[left]

            left += 1
            right -= 1

