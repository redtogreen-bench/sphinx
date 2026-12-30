"""module with trailing underscores everywhere"""


class class_:
    """Class"""

    def method_(_arg):  # ruff: ignore[instance-method-receiver-not-named-self]
        """Method"""
        pass


def function_(_arg):
    """Function"""
    pass
