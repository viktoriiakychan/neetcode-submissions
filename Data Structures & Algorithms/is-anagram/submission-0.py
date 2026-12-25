class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash1 = [0] * 26
        hash2 = [0] * 26

        for ch in s:
            hash1[ord(ch) - ord('a')] += 1
        for ch in t:
            hash2[ord(ch) - ord('a')] += 1

        return hash1 == hash2