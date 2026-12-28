class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        best = 0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1;                      # add s[right] to count

            while (right - left + 1) - max(count.values()) > k:     # length - most frequent
                count[s[left]] = count.get(s[left], 0) - 1
                left+=1                  # remove s[left] from count
                                  # move left

            best = max(best, right - left + 1)

        return best