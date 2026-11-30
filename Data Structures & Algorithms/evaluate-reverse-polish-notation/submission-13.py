# Runtime Complexity: O(n)
# Space Compexity: O(n)

from math import trunc

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = {'+', '-', '*', '/'}

        def operation(operand, val1, val2):
            if operand == '+':
                return val1 + val2
            elif operand == '-':
                return val2 - val1
            elif operand == '*':
                return val1 * val2
            elif operand == '/':
                return trunc(val2 / val1)

        for val in tokens:
            if val in operands:
                val1 = int(stack.pop())
                val2 = int(stack.pop())
                stack.append(operation(val, val1, val2))
            else:
                stack.append(val)

        return int(stack[0])




