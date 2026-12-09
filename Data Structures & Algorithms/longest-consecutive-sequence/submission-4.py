class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        nums_set = set(nums)
        longest_count = 1
        for i in nums_set:
            if i - 1 not in nums_set:
                c = 1
                while i + c in nums_set:
                    c += 1
                longest_count = max(longest_count, c)
        return longest_count
