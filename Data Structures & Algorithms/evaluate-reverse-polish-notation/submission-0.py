class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if not tokens:
            return 0
        stack=[]
        signs = {"+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b),
        }
        for c in tokens:
            if c in signs:
                num2= stack.pop()
                num1= stack.pop()
                stack.append(signs[c](num1, num2))
            else:
                stack.append(int(c))
        return stack[0]


        