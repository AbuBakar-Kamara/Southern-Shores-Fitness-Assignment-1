"""Pilates class type module for Southern Shores Fitness."""

from fitness_class import FitnessClass


class PilatesClass(FitnessClass):
    """Represent the Pilates fitness class type."""

    def __init__(self):
        """Create a Pilates fitness class type with its fixed capacity."""
        super().__init__("Pilates", 3)

    def class_description(self):
        """Return a description specific to Pilates."""
        return "Pilates focuses on core strength and controlled movement."
