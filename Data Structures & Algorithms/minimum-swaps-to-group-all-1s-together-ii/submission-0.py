class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        ones = sum(nums)
        n = len(nums)
        if ones == 0 or ones == n: return 0
        nums = nums + nums
        c1 = 0
        for i in range(ones):
            if nums[i] == 1: c1+=1
        maxones = c1
        for i in range(ones, n+ones):
            if nums[i-ones] == 1: c1-=1
            if nums[i] == 1: c1+=1
            maxones = max(maxones, c1)
        return ones - maxones
        
