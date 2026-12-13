class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top = 0
        right = len(matrix[0]) - 1


        bottom = len(matrix) - 1
        left = 0


        result = []


        while top <= right and left <= bottom:
            for i in range(left, right + 1):
                element = matrix[top][i]
                result.append(element)
            top+=1

            for j in range(top, bottom + 1):
                element = matrix[j][right]
                result.append(element)

            right -= 1


            if top <= bottom:

                for i in range(right, left - 1, -1):
                    element = matrix[bottom][i]
                    result.append(element)

                bottom -= 1


            if left <= right:
                for i in range(bottom, top - 1, -1):
                    element = matrix[i][left]
                    result.append(element)

                left +=1

        return result