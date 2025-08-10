class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        t_nums = []
        for i in range(len(nums)):
            if nums[i] in t_nums:
                return [t_nums.index(nums[i]),i]
            else:
                t_nums.append(target-nums[i])