class Solution:
    '''def isPalindrome(self, s: str) -> bool:
        cleaned = []
        for c in s:
            if c.isalnum():
                cleaned.append(c)
        t = "".join(cleaned)
        t2 = t.lower()
        return (t2 == t2[::-1])'''

    def isPalindrome(self , s: str) -> bool: 
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[right].lower() != s[left].lower():
                return False
            else:
                right -= 1
                left += 1
        return True
