class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        before = [0] * n # tallest on the left
        after = [0] * n # tallest on the left

        before[0] = height[0]
        for i in range(1,n):
            before[i] = max(before[i-1], height[i])
        
        after[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            after[i] = max(after[i+1], height[i])
        
        total = 0

        for i in range(n):
            total += min(before[i], after[i]) - height[i]

        return total
        


