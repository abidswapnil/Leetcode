class Solution:
    def averageWaitingTime(self, arr):
        prep_time = arr[0][0]
        wt_time = 0
        
        for i in range(len(arr)):
            arrival_time = arr[i][0]
            if prep_time < arrival_time:
                prep_time = arrival_time
            finish_time = prep_time + arr[i][1]
            wt_time += finish_time - arrival_time
            prep_time = finish_time
            
        return wt_time / len(arr)