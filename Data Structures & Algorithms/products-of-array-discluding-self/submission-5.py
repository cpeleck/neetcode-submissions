class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        multiply prefix and post fix
        prefix area for [1, 2, 4, 6]
        [1, 1, 2, 8]

        post create for right side
        [48, 24, 6, 1]
        '''
        pre = [1] * len(nums)
        for i in range(1, len(nums)):
            pre[i] *= nums[i - 1]
            pre[i] *= pre[i - 1]

        post = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            post[i] *= post[i + 1]
            post[i] *= nums[i + 1]
        
        for i in range(len(post)):
            pre[i] *= post[i]
        
        return pre