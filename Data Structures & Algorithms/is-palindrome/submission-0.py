class Solution:
    def isPalindrome(self, s: str) -> bool:
        ss = "".join(c for c in s if c.isalnum()).lower()
        print(ss)
        start, end = 0, len(ss)-1

        for ch in ss:
            if ss[start] != ss[end]:
                return False
            start+=1;
            end-=1
        return True
        