class Solution:
    def minProcessingTime(self, processorTime: List[int], tasks: List[int]) -> int:
      tasks.sort(reverse=True)
      processorTime.sort()
      min_time, cores = 0, 0
      
      for i in range(len(processorTime)):
        min_time = max(min_time, processorTime[i]+max(tasks[cores:cores+4]))
        cores += 4
      
      return min_time