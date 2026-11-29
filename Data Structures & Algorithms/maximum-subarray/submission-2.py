class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        max_array = 0
        
        for n in nums:
            if max_array < 0:
                max_array = 0
            max_array += n
            res = max(res, max_array)

        return res
        