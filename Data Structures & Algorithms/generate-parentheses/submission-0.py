class Solution:
    

    def generateParenthesis(self, n: int) -> List[str]:
        
        ans = []
        def checker(n, total, idx, subset):
            if idx == n: 
                if total == 0:
                    ans.append(''.join(subset.copy()))
                return
            if total > n//2: return
            if total<0: return

            subset.append("(")
            checker(n, total+1, idx+1, subset)
            subset.pop()
            subset.append(")")
            checker(n,total-1, idx+1, subset)
            subset.pop()
        checker(n*2,0,0,[])
        return ans
