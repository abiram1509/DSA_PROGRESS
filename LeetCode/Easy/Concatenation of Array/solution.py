class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x= len(nums)
        for i in range(x):
            nums.append(nums[i])
        return nums