class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        l = []
        operators = '+-*/'

        if len(l)==1:
            return int(l[0])

        for i in tokens:
            if i not in operators:
                l.append(i)
            else:
                val2 = int(l.pop())
                val1 = int(l.pop())
                match i:
                    case "+": l.append(val1+val2)
                    case "-": l.append(val1-val2)
                    case "*": l.append(val1*val2)
                    case "/": l.append(val1/val2)
        return int(l[0])