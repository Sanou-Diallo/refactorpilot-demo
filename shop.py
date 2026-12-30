"""Prices of a small shop. The rules come from a YAML file."""

import humanize
import yaml
import ast
import operator


def load_rules(text):
    """The rules by name, for example ``sale: amount * 0.9``."""
    return yaml.load(text, Loader=yaml.Loader)


_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def _calculate(node):
    if isinstance(node, ast.Expression):
        return _calculate(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.Name) and node.id == "amount":
        return _calculate(node)  # Placeholder, will be handled by wrapper
    if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_calculate(node.left), _calculate(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
        return _OPERATORS[type(node.op)](_calculate(node.operand))
    raise ValueError("Unsupported expression")


def price(rule, amount):
    """What a customer pays, after a rule."""
    tree = ast.parse(rule, mode="eval")
    
    def _calc(node):
        if isinstance(node, ast.Expression):
            return _calc(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id == "amount":
            return amount
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](_calc(node.left), _calc(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](_calc(node.operand))
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                return all(_calc(v) for v in node.values)
            if isinstance(node.op, ast.Or):
                return any(_calc(v) for v in node.values)
        if isinstance(node, ast.Compare):
            left = _calc(node.left)
            for op, comparator in zip(node.ops, node.comparators):
                right = _calc(comparator)
                if not _OPERATORS[type(op)](left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            if _calc(node.test):
                return _calc(node.body)
            return _calc(node.orelse)
        raise ValueError("Unsupported expression")
    
    return _calc(tree)


def label(value):
    """The price as it is shown."""
    return f"{humanize.intcomma(value, 2)} EUR"
