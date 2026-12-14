class MinStack:

    def __init__(self):
        self.stack = []
        self.stack_min = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(val)
            self.stack_min.append(val)
        else:
            self.stack_min.append(min(val, self.stack_min[-1]))
            self.stack.append(val)

    def pop(self) -> None:
        if self.stack:
            pop_val = self.stack[-1]
            del self.stack[-1]
            
            del self.stack_min[-1]

            return pop_val
        return False

    def top(self) -> int:
        if self.stack:
            top_val = self.stack[-1]
            return top_val
        return False

    def getMin(self) -> int:
        
        return self.stack_min[-1]