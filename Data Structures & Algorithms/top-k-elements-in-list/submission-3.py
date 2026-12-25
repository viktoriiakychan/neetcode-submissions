class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {n:0 for n in set(nums)}

        for n in nums:
            hash[n] += 1
        
        hash = dict(sorted(hash.items(), key=lambda x: x[1], reverse=True))
        l = []
        for i in range(0, k):
           l.append(list(hash)[i]) 
        return l