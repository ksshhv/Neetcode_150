'''
class Solution:
    def encode(self, strs: List[str]) -> str:
        s = "" 
        for i in strs:
            s+=(i+"é")
        return s
    def decode(self, s: str) -> List[str]:
        out = []
        word = ""
        for i in range(len(s)):
            if s[i]=="é":
                out.append(word)
                word = ""
            elif i == len(s):
                word+=s[i]
                out.append(word)
            else :
                word+=s[i]
        return out
'''

class Solution:
    def encode(self, strs: List[str]) -> str:
        s = ""

        return s
    def decode(self, s: str) -> List[str]:
        out = []
        return out