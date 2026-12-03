class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        max_counter = 0
        for num in nums:
            if num == 0:
                if counter > max_counter:
                    max_counter = counter
                counter = 0 # reset counter
            elif num == 1:
                counter += 1
        
        return max(max_counter,counter)

        