class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        def checker(idx, subset):
            if idx == len(nums):
                ans.append(subset.copy())
                return
            
            subset.append(nums[idx])
            checker(idx+1, subset)
            subset.pop()

            next_idx = idx+1
            while next_idx < len(nums) and nums[next_idx] == nums[idx]:
                next_idx+=1
            
            checker(next_idx, subset)
        checker(0,[])

        return ans