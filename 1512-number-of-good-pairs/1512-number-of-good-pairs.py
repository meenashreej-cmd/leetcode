class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        nums.sort()
        l=0
        c=0
        for r in range(len(nums)):
            if nums[l]==nums[r]:
                c+=r-l
            else:
                l=r
        return c 
        
        