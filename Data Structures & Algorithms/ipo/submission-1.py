import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        n = len(profits)
        proj = []
        for i in range(n):
            proj.append([capital[i], profits[i]])
        proj.sort()
        pq = []
        i = 0
        res = w
        while k>0 and (i<n or len(pq)>0):
            while i<n and w>=proj[i][0]:
                heapq.heappush(pq, (-proj[i][1]))
                i+=1
            if len(pq) == 0: break
            prof = -heapq.heappop(pq)
            res+=prof
            w+=prof
            k-=1
        return res