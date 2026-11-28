class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_sub = nums[0]
        currSum = 0

        for n in nums:
            if currSum < 0:
                currSum = 0
            currSum += n
            curr_sub = max(curr_sub, currSum)

        return curr_sub
        