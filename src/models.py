import os
import sys

class Model:
    """Model (class)."""
    def __init__(self, name):
        """Init.

        Args: name.
        """
        self.name = name

    def __str__(self):
        return self.name
