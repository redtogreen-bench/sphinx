"""
submodule
"""  # ruff: ignore[multiline-docstring-summary-on-separate-line]

raise RuntimeError('This module should not get imported')  # ruff: ignore[string-literal-in-exception, raise-exception-with-message]


def decorator(f):
    return f


@decorator
def func1(a, b):
    """
    this is func1
    """  # ruff: ignore[multiline-docstring-summary-on-separate-line]
    return a, b


@decorator
class Class1:
    """this is Class1"""


class Class3:
    """this is Class3"""

    class_attr = 42
    """this is the class attribute class_attr"""
