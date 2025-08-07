class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort()
        ans = [[intervals[0][0]]]
        maxi = intervals[0][1]
        
        for i in range(1, len(intervals)):
          if intervals[i][0] > maxi:
            ans[-1].append(maxi)
            ans.append([intervals[i][0]])
            
          maxi = max(maxi, intervals[i][1])
          
        ans[-1].append(maxi)
        return ans