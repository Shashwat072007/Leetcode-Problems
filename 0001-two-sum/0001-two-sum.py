class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        x = len(nums)
        for i in range(x):
            for j in range(i+1 , x):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return []