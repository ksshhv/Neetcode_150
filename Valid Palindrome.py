class Solution:
    def isPalindrome(self, s: str) -> bool:
        ss=""
        for i in range(len(s)):
            if (47<ord(s[i])<58) or (64<ord(s[i])<91):
                ss+=s[i]
            elif (96<ord(s[i])<123):
                ss+=chr(ord(s[i])-32)
        l = len(ss)
        'print(ss)'
        for i in range(l//2):
            if (ss[i]!=ss[l-i-1]):
                return False
        return True