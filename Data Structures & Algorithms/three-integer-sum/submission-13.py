class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        [-1,0,1,2,-1,-4]
        [-4, -1, -1, 0, 1, 2]
        '''
        nums.sort()
        res = []

        for a, n in enumerate(nums):
            if a > 0 and n == nums[a - 1]:
                continue 
            
            l, r = a + 1, len(nums) - 1
            while l < r:
                threeSum = n + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([n, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res