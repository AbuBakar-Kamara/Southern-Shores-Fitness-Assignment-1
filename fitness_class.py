"""Fitness class type module for Southern Shores Fitness."""


class FitnessClass:
    """Represent a general fitness class type.

    A fitness class type stores the class name and the fixed maximum number
    of members allowed in any scheduled session of that class.
    """

    def __init__(self, name, max_members):
        """Create a fitness class type with a name and maximum capacity."""
        self.name = name
        self.max_members = max_members

    @property
    def name(self):
        """Return the fitness class name."""
        return self._name

    @name.setter
    def name(self, name):
        """Set the fitness class name after checking it is valid."""
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Fitness class name must be a non-empty string.")
        self._name = name.strip()

    @property
    def max_members(self):
        """Return the maximum number of members for this class type."""
        return self._max_members

    @max_members.setter
    def max_members(self, max_members):
        """Set the maximum number of members after checking it is valid."""
        if not isinstance(max_members, int) or max_members <= 0:
            raise ValueError("Maximum members must be a positive integer.")
        self._max_members = max_members

    def class_description(self):
        """Return a general description of the fitness class type."""
        return "General fitness class."

    def __str__(self):
        """Return the fitness class name as a readable string."""
        return self.name
