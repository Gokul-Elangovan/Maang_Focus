class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        left=0
        m=len(matrix)
        n=len(matrix[0])
        right=(m*n)-1

        while left<=right:
            mid=(left+right)//2
            mid_value=matrix[int(mid/n)][mid%n]

            if mid_value==target:
                return True
            elif mid_value>=target:
                right=mid-1
            else:
                left=mid+1
        return False

