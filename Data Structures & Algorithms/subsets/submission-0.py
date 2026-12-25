class Solution:
    def subset_sol(self, nums):
        ans = []
        def subset_recurr(nums, idx, subset):
            if idx >= len(nums):
                ans.append(subset.copy())
                return
            
            subset.append(nums[idx])
            subset_recurr(nums, idx+1, subset)
            subset.pop()
            subset_recurr(nums, idx+1, subset)
        subset_recurr(nums, 0, [])
        return ans

        
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        return self.subset_sol(nums)
        