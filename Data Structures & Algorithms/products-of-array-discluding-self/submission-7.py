class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        multiply prefix and post fix
        prefix area for [1, 2, 4, 6]
        [1, 1, 2, 8]

        post create for right side
        [48, 24, 6, 1]
        '''
        res = [1] * len(nums)
        pre = 1
        for i in range(1, len(nums)):
            pre *= nums[i - 1]
            res[i] *= pre
        #print(res)

        post = 1
        for i in range(len(nums) - 2, -1, -1):
            post *= nums[i + 1]
            res[i] *= post
        
        return res