class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        num = max(piles)

        l, r = 1, num
        res = 0

        while l <= r:
            hrs = 0
            mid = l + (r-l) // 2

            for n in piles:
                hrs += math.ceil(n/mid)
            
            if hrs<= h:
                res = mid
                r = mid-1
            if hrs > h:
                l = mid+1
        return res

            

