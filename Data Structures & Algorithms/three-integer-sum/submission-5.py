class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            l, r = i+1, len(nums)-1
            while l < r:
                curr = nums[i] + nums[l] + nums[r]
                # print([[i, nums[i]], [l, nums[l]], [r, nums[r]]], curr)
                if curr == 0:
                    currlist = [nums[i], nums[l], nums[r]]
                    if currlist not in res:
                        res.append(currlist)
                    l += 1
                    r -= 1
                elif curr < 0:
                    l += 1
                else:
                    r -= 1
        return res