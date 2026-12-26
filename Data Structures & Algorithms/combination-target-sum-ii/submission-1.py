class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()
        def checker(idx, subset, summer):
            if summer == target:
                ans.append(subset.copy())
                return
            if idx >= len(candidates) or summer>target:
                return
            
            subset.append(candidates[idx])
            checker(idx+1, subset, summer+candidates[idx])
            subset.pop()

            next_idx = idx+1
            while next_idx<len(candidates) and candidates[next_idx] == candidates[idx]:
                next_idx+=1
            
            checker(next_idx, subset, summer)

        checker(0,[],0)
    
        return ans