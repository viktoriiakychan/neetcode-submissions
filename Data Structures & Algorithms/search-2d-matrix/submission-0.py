class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            arr = matrix[i]
            l = 0
            r = len(arr) - 1

            while l <= r:
                mid = l +(r-l) // 2

                if arr[mid] == target:
                    return True
                elif target > arr[mid]:
                    l = mid +1
                else:
                    r = mid - 1
        return False
                