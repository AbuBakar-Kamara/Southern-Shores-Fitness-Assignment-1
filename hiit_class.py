"""HIIT class type module for Southern Shores Fitness."""

from fitness_class import FitnessClass


class HIITClass(FitnessClass):
    """Represent the HIIT fitness class type."""

    def __init__(self):
        """Create a HIIT fitness class type with its fixed capacity."""
        super().__init__("HIIT", 2)

    def class_description(self):
        """Return a description specific to HIIT."""
        return "HIIT focuses on short bursts of high-intensity exercise."
