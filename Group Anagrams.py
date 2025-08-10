class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        keys = []
        out = []
        for i in strs:
            l = [0]*26
            for j in i:
                l[ord(j)-ord("a")] += 1 
            if l in keys:
                out[keys.index(l)].append(i)
            else: 
                keys.append(l)
                out.append([i])
        return out