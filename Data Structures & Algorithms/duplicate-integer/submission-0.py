class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        h = dict()
        for i in nums:
            h[i] = h.get(i,0)+1
            if h[i]>1:
                return True
        return False