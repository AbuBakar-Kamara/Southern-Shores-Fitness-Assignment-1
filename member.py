"""Member module for Southern Shores Fitness."""


class Member:
    """Represent a gym member with a unique identifier and name."""

    def __init__(self, member_id, name):
        """Create a member with a unique member ID and name."""
        self.member_id = member_id
        self.name = name

    @property
    def member_id(self):
        """Return the member's unique identifier."""
        return self._member_id

    @member_id.setter
    def member_id(self, member_id):
        """Set the member ID after checking it is valid."""
        if not isinstance(member_id, str) or member_id.strip() == "":
            raise ValueError("Member ID must be a non-empty string.")
        self._member_id = member_id.strip()

    @property
    def name(self):
        """Return the member's name."""
        return self._name

    @name.setter
    def name(self, name):
        """Set the member's name after checking it is valid."""
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Member name must be a non-empty string.")
        self._name = name.strip()

    def enrol_in_session(self, session):
        """Ask a fitness session to enrol this member."""
        return session.enrol_member(self)

    def leave_session(self, session):
        """Ask a fitness session to remove this member."""
        return session.remove_member(self)

    def __eq__(self, other):
        """Compare members by their unique member ID."""
        if not isinstance(other, Member):
            return False
        return self.member_id == other.member_id

    def __hash__(self):
        """Return a hash based on the unique member ID."""
        return hash(self.member_id)

    def __str__(self):
        """Return the member in a readable format."""
        return f"{self.member_id} - {self.name}"
