class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row_size = len(matrix[0])-1
        for row in range(len(matrix)):
            if (target>=matrix[row][0] and target<=matrix[row][row_size]):
                low,high = 0, row_size
                while low<=high:
                    mid = (low+high)//2

                    if matrix[row][mid] == target:
                        return True
                    elif target<matrix[row][mid]:
                        high=mid-1
                    else:
                        low=mid+1
        return False