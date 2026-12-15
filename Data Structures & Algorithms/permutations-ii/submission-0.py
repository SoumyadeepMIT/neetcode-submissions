class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = set()
        def back(temp):
            if len(temp) == len(nums):
                res.add(tuple(temp))
                return
            for i in range(len(nums)):
                if nums[i]!=-11:
                    temp.append(nums[i])
                    nums[i] = -11
                    back(temp)
                    nums[i] = temp[-1]
                    temp.pop()
        back([])
        return list(res)