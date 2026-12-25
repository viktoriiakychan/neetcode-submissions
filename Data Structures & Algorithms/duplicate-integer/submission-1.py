class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = set(nums)
        
        return len(nums) > len(hash)
            
        