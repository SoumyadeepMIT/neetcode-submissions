class Solution:
    def poss(self, weights, days, mid):
        d = 1
        curr = 0
        for w in weights:
            curr+=w
            if curr>mid:
                curr = w
                d+=1
            if d>days: return False
        return d<=days
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        r = sum(weights)
        l = max(weights)
        res = r
        while l<=r:
            mid = (l+r)//2
            if self.poss(weights, days, mid):
                res = mid
                r = mid-1
            else:
                l = mid+1
        return res