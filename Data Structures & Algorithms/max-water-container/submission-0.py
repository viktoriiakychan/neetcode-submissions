class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end = 0, len(heights) - 1
        res = 0
        for i in range(0, len(heights)):
            width = end - start
            height = min(heights[start], heights[end])

            area = width * height
            res = max(res, area)

            if height == heights[start]:
                start +=1 
            elif height == heights[end]:
                end -=1
            else:
                start +=1
                end-=1
        return res





            

