class Solution:

    def encode(self, strs: List[str]) -> str:
        new = [""] * len(strs)
        i = 0
        for s in strs:
            new[i] = str(len(s)) + '#' + s
            i += 1
        return "".join(new)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':        # find the end of the number
                j += 1
            length = int(s[i:j])
            start = j + 1             # first letter of the word
            res.append(s[start:start + length])
            i = start + length        # jump to the next word
        return res