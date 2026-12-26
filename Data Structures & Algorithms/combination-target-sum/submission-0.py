class Solution:
    
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        def checker(idx, subset, summer):
            
            if summer == target:
                ans.append(subset.copy())
                return
            if idx==len(nums) or summer>target:
                return
                        
            subset.append(nums[idx])
            
            checker(idx, subset, summer+nums[idx])
            subset.pop()
            checker(idx+1, subset, summer)
            
        checker(0,[],0)
        return ans