class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        nums.sort()
        l=0 
        m=0
        for r in range(len(nums)):
            while nums[r]> 2*nums[l]:
                l+=1
            for i in range(l,r+1):
                m=max(m,nums[i]^nums[r])
        return m