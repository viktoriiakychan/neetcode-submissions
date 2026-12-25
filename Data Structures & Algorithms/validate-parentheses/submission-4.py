class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:                 # odd length can never be valid
            return False
            
        dic = {"{": "}", "[": "]", "(": ")"}
        stack = []

        for ch in s:
            if ch in dic:
                stack.append(ch)
            else:
                if stack and ch == dic[stack[-1]]:
                    stack.pop()
                else:
                    return False
        return not stack 


        