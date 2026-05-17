"""Fitness session module for Southern Shores Fitness."""

from fitness_class import FitnessClass
from trainer import Trainer


class FitnessSession:
    """Represent one scheduled session of one fitness class type.

    The session controls all enrolment rules. External code can read the
    enrolled members but cannot directly modify the internal enrolment list.
    """

    def __init__(self, fitness_class, date_time, trainer):
        """Create a scheduled session with a class type, date/time and trainer."""
        self.fitness_class = fitness_class
        self.date_time = date_time
        self.trainer = trainer
        self._enrolled_members = []

    @property
    def fitness_class(self):
        """Return the fitness class type used by this session."""
        return self._fitness_class

    @fitness_class.setter
    def fitness_class(self, fitness_class):
        """Set the fitness class type after checking it is valid."""
        if not isinstance(fitness_class, FitnessClass):
            raise TypeError("fitness_class must be a FitnessClass object.")
        self._fitness_class = fitness_class

    @property
    def date_time(self):
        """Return the scheduled date and time as text."""
        return self._date_time

    @date_time.setter
    def date_time(self, date_time):
        """Set the scheduled date and time after checking it is valid."""
        if not isinstance(date_time, str) or date_time.strip() == "":
            raise ValueError("Date and time must be a non-empty string.")
        self._date_time = date_time.strip()

    @property
    def trainer(self):
        """Return the trainer leading this session."""
        return self._trainer

    @trainer.setter
    def trainer(self, trainer):
        """Set the trainer after checking it is valid."""
        if not isinstance(trainer, Trainer):
            raise TypeError("trainer must be a Trainer object.")
        self._trainer = trainer

    @property
    def enrolled_members(self):
        """Return enrolled members as a tuple to protect the internal list."""
        return tuple(self._enrolled_members)

    def get_enrolled_count(self):
        """Return the number of members currently enrolled in this session."""
        return len(self._enrolled_members)

    def has_space(self):
        """Return True if this session still has space for another member."""
        return self.get_enrolled_count() < self.fitness_class.max_members

    def enrol_member(self, member):
        """Enrol a member if the member is not already enrolled and space exists."""
        if self._is_member_enrolled(member):
            return f"{member.name} is already enrolled in {self.fitness_class.name}."

        if not self.has_space():
            return f"Cannot enrol {member.name}. {self.fitness_class.name} session is full."

        self._enrolled_members.append(member)
        return f"{member.name} has been enrolled in {self.fitness_class.name}."

    def remove_member(self, member):
        """Remove a member from this session if the member is enrolled."""
        if not self._is_member_enrolled(member):
            return f"{member.name} is not enrolled in {self.fitness_class.name}."

        self._enrolled_members.remove(member)
        return f"{member.name} has been removed from {self.fitness_class.name}."

    def get_summary(self):
        """Return a formatted summary of this scheduled fitness session."""
        lines = [
            f"Fitness Class: {self.fitness_class.name}",
            f"Date and Time: {self.date_time}",
            f"Trainer: {self.trainer}",
            f"Enrolled Members ({self.get_enrolled_count()}/{self.fitness_class.max_members}):"
        ]
        lines.extend(self._format_member_list())
        return "\n".join(lines)

    def _is_member_enrolled(self, member):
        """Return True if the member is already enrolled in this session."""
        return member in self._enrolled_members

    def _format_member_list(self):
        """Return the enrolled member list formatted for the session summary."""
        if len(self._enrolled_members) == 0:
            return ["- No members enrolled"]

        member_lines = []
        for member in self._enrolled_members:
            member_lines.append(f"- {member}")
        return member_lines

    def __str__(self):
        """Return the scheduled session summary as a readable string."""
        return self.get_summary()
