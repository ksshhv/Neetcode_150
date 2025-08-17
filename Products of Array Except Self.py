class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod_before, prod_after, out = [1], [1], []
        pb, pa = 1, 1
        for i in range(1,len(nums)):
            pb *= nums[i-1] 
            pa *= nums[len(nums)-i]
            prod_before.append(pb)
            prod_after.append(pa)
        for i in range(len(nums)):
            out.append(prod_before[i]*prod_after[len(nums)-i-1])
        return out