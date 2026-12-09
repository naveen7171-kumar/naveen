class Solution:
    def removeElement(self, nums, val):
        result = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[result] = nums[i]
                result += 1
        return result