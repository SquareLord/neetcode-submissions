class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i in range(len(nums)):
            if dict.get(nums[i]) is not None:
                return [dict.get(nums[i]), i]
            dict[target - nums[i]] = i
        return [0, 0]
        