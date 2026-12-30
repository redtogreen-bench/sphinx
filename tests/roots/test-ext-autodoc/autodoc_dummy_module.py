from dummy import *  # ruff: ignore[star-import]


def test():
    """Dummy function using dummy.*"""
    dummy_function()  # ruff: ignore[possibly-undefined-name-with-star-import]
