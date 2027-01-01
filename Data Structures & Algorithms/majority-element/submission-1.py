class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash = {}

        for n in nums:
            hash[n] = hash.get(n,0) + 1
        
        res = min(nums)
        
        for key,value in hash.items():
            if value > len(nums)/2:
                res = max(res,key)
        return res