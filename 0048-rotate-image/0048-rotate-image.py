class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # NeetCode's solution
        n = len(matrix)
        left, right = 0, n - 1
        top, bottom = 0, n - 1
        
        while left < right:
            for i in range(right - left):
                # move top left to top right
                topRight = matrix[top + i][right]
                matrix[top + i][right] = matrix[top][left + i]
                
                # move top right to bottom right
                bottomRight = matrix[bottom][right - i]
                matrix[bottom][right - i] = topRight
                
                # move bottom right to bottom left
                bottomLeft = matrix[bottom - i][left]
                matrix[bottom - i][left] = bottomRight

                # move bottom left to top left
                matrix[top][left + i] = bottomLeft
            
            left += 1
            right -= 1
            top += 1
            bottom -= 1