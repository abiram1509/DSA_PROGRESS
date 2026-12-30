class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        for r in nums[:]:
            if r == val:
                nums.remove(val)

        return len(nums)
            
