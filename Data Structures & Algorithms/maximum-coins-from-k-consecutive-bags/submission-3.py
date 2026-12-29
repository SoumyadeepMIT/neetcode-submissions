class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        def best(segs):
            segs.sort()
            n = len(segs)
            res = cur = j = 0          # cur = coins from fully covered segments
            for i in range(n):
                end = segs[i][0] + k - 1
                while j < n and segs[j][1] <= end:
                    l, r, c = segs[j]
                    cur += (r - l + 1) * c
                    j += 1

                partial = 0            # segment j may be cut off by the window
                if j < n:
                    partial = max(0, end - segs[j][0] + 1) * segs[j][2]
                res = max(res, cur + partial)

                if j > i:              # drop segment i before moving on
                    l, r, c = segs[i]
                    cur -= (r - l + 1) * c
                else:                  # segment i alone is longer than k
                    j = i + 1
            return res

        return max(best(coins), best([[-r, -l, c] for l, r, c in coins]))