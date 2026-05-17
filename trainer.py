"""Trainer module for Southern Shores Fitness."""


class Trainer:
    """Represent a trainer who leads scheduled fitness sessions."""

    def __init__(self, name, expertise):
        """Create a trainer with a name and area of expertise."""
        self.name = name
        self.expertise = expertise

    @property
    def name(self):
        """Return the trainer's name."""
        return self._name

    @name.setter
    def name(self, name):
        """Set the trainer's name after checking it is valid."""
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Trainer name must be a non-empty string.")
        self._name = name.strip()

    @property
    def expertise(self):
        """Return the trainer's area of expertise."""
        return self._expertise

    @expertise.setter
    def expertise(self, expertise):
        """Set the trainer's expertise after checking it is valid."""
        if not isinstance(expertise, str) or expertise.strip() == "":
            raise ValueError("Trainer expertise must be a non-empty string.")
        self._expertise = expertise.strip()

    def __str__(self):
        """Return the trainer in a readable format."""
        return f"{self.name} ({self.expertise})"
