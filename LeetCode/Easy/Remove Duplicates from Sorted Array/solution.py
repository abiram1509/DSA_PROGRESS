class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        i, r = 0, 1

        while r < len(nums):
            if nums[i] != nums[r]:
                i += 1
                nums[i] = nums[r]
            r += 1
        return i+1