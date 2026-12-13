class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + '#' + word
        return res
    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            j = i
            while s[i] != '#':
                i += 1
            length = int(s[j : i])
            res.append(s[i + 1: i + 1 + length])
            i = i + 1 + length
        return res