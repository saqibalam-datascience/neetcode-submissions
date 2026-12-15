class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])
        low,high = 0, row*col-1

        while low<=high:
            mid = (low+high)//2

            r = mid//col
            c = mid%col

            val = matrix[r][c]

            if val == target:
                return True
            elif target<val:
                high=mid-1
            else:
                low=mid+1
        return False