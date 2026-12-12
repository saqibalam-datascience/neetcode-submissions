class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        paran = {
            ')': '(', 
            '}': '{', 
            ']': '['
        }
        
        for b in s:
            if b in '({[':
                stack.append(b)                             # Fix 1: Pass (b) to append
            elif stack and stack[-1] == paran[b]:
                stack.pop()
            else:
                return False
                
        return len(stack) == 0                              # Fix 2: Ensure stack is empty
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        paran = {
            ')': '(', 
            '}': '{', 
            ']': '['
        }
        
        for b in s:
            if b in '({[':
                stack.append(b)                             # Fix 1: Pass (b) to append
            elif stack and stack[-1] == paran[b]:
                stack.pop()
            else:
                return False
                
        return len(stack) == 0                              # Fix 2: Ensure stack is empty
