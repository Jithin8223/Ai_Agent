import ast
import operator

from .base import BaseTool


class CalculatorTool(BaseTool):

    name = "calculator"
    description = "Safely evaluate mathematical expressions."

    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def _evaluate(self, node):

        if isinstance(node, ast.Constant):
            return node.value

        if isinstance(node, ast.Num):
            return node.n

        if isinstance(node, ast.BinOp):
            return self.OPERATORS[type(node.op)](
                self._evaluate(node.left),
                self._evaluate(node.right),
            )

        if isinstance(node, ast.UnaryOp):
            return self.OPERATORS[type(node.op)](
                self._evaluate(node.operand)
            )

        raise ValueError("Invalid mathematical expression.")

    def run(self, expression):

        try:

            tree = ast.parse(expression, mode="eval")

            result = self._evaluate(tree.body)

            return {
                "success": True,
                "expression": expression,
                "result": result,
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e),
            }