class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        can_start = [0]*len(nums)
        for i in range(len(nums)):
            if nums[i]-1 not in nums:
                can_start[i] = 1

        out = 0
        for i in range(len(nums)):
            seq_len = 1
            if can_start[i]:
                num = nums[i]
                while (num + 1) in nums:
                    num+=1
                    seq_len+=1
                if seq_len>=out:
                    out = seq_len

        return out