class Solution:
    def isValid(self, s: str) -> bool:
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


        