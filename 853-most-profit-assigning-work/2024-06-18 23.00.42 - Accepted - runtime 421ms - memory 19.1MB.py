class Solution:
    def maxProfitAssignment(
        self, difficulty: List[int], profit: List[int], worker: List[int]
    ) -> int:
        hmap = defaultdict()
        for k in range(len(difficulty)):
            hmap[difficulty[k]] = max(profit[k], hmap.get(difficulty[k], profit[k]))

        worker.sort(reverse=True)
        difficulty.sort(key=lambda x: -hmap[x])

        ans, i, j = 0, 0, 0

        while i < len(worker) and j < len(difficulty):
            if worker[i] >= difficulty[j]:
                ans += hmap[difficulty[j]]
                i += 1
            else:
                j += 1

        return ans

        return ans
