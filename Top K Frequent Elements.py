class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l = {}
        for i in nums:
            l[i] = 1 + l.get(i,0)
        freq = [[] for _ in range(len(nums)+1)]

        for i in l:
            freq[l[i]].append(i)
        
        r = len(nums)
        out = []
        while r>0:
            if freq[r] != []:
                out+=freq[r]
            r-=1
        out
        return out[0:k]