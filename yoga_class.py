"""Yoga class type module for Southern Shores Fitness."""

from fitness_class import FitnessClass


class YogaClass(FitnessClass):
    """Represent the Yoga fitness class type."""

    def __init__(self):
        """Create a Yoga fitness class type with its fixed capacity."""
        super().__init__("Yoga", 3)

    def class_description(self):
        """Return a description specific to Yoga."""
        return "Yoga focuses on flexibility, balance, and breathing."
