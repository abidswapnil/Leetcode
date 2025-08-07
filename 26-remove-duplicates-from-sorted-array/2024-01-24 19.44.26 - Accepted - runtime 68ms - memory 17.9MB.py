class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
      # put the first element as current element 
      curr = nums[0]

      # 'i' is the index we are starting from
      # 'pos' is the position of current element
      # 'lenn' is the length of unique elements we've visited
      i, pos, lenn = 1, 0, 1
      
      while i < len(nums):

        # check elements one by one if it's not equal to the current element
        if nums[i] != curr:
          pos += 1               # go to next position 
          lenn += 1              # you have visited new element so increase lenght by 1
          curr = nums[i]         # update the current element with new element  
          nums[pos] = curr       # put the current element in the new positon

        # keep visiting either nums[i] match with current or not
        i += 1
        
      return lenn

