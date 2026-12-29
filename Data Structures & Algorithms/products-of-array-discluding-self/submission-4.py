class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr1 = [1]
        arr2 = [1]
        res = []

        i = 0
        while i < len(nums):
            arr1.append(arr1[i] * nums[i])
            i+=1

        i = 0
        while i < len(nums): 
            arr2.append(arr2[i] * nums[len(nums) - i - 1])
            i+=1
        

        i = 0
        j = len(nums) - 1
        while i < len(nums):
            res.append(arr1[i] * arr2[j])
            i+=1
            j-=1
        
        return res
