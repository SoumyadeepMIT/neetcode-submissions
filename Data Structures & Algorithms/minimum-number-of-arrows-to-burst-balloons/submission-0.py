class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key = lambda x:x[1])
        end = points[0][1]
        res = 1
        for ps,pe in points:
            if ps>end:
                res+=1
                end = pe
        return res