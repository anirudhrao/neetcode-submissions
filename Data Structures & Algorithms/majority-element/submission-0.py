class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        num_occ = {}
        max_occ = 0
        max_num = 0
        for num in nums:
            num_occ[num] = num_occ.get(num, 0) + 1
            if num_occ[num] > max_occ:
                max_occ = num_occ[num]
                max_num = num
        return max_num