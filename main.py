"""Main test module for the Southern Shores Fitness assignment."""

from yoga_class import YogaClass
from pilates_class import PilatesClass
from hiit_class import HIITClass
from trainer import Trainer
from member import Member
from fitness_session import FitnessSession


def print_section(title):
    """Print a simple heading for each test scenario."""
    print(title)
    print("-" * len(title))


def test_successful_enrolment():
    """Test members enrolling successfully into a session with available space."""
    print_section("Successful Enrolment Test")

    yoga = YogaClass()
    trainer = Trainer("Emma Wilson", "Yoga")
    session = FitnessSession(yoga, "2025-09-10 09:00", trainer)

    member1 = Member("M001", "Ava Smith")
    member2 = Member("M002", "Noah Brown")

    print(member1.enrol_in_session(session))
    print(member2.enrol_in_session(session))
    print(session.get_summary())
    print()


def test_duplicate_enrolment():
    """Test that a member cannot enrol in the same session twice."""
    print_section("Duplicate Enrolment Test")

    pilates = PilatesClass()
    trainer = Trainer("Liam Jones", "Pilates")
    session = FitnessSession(pilates, "2025-09-11 10:30", trainer)

    member = Member("M003", "Mia Davis")

    print(member.enrol_in_session(session))
    print(member.enrol_in_session(session))
    print(session.get_summary())
    print()


def test_full_session():
    """Test that a session rejects enrolment when its capacity is full."""
    print_section("Full Session Test")

    hiit = HIITClass()
    trainer = Trainer("Sophia Taylor", "HIIT")
    session = FitnessSession(hiit, "2025-09-12 18:00", trainer)

    member1 = Member("M004", "Ethan Miller")
    member2 = Member("M005", "Isla Wilson")
    member3 = Member("M006", "Lucas Moore")

    print(member1.enrol_in_session(session))
    print(member2.enrol_in_session(session))
    print(member3.enrol_in_session(session))
    print(session.get_summary())
    print()


def test_remove_member():
    """Test removing a member and rejecting removal of a non-enrolled member."""
    print_section("Remove Member Test")

    yoga = YogaClass()
    trainer = Trainer("Olivia Martin", "Yoga")
    session = FitnessSession(yoga, "2025-09-13 07:30", trainer)

    member1 = Member("M007", "Grace Lee")
    member2 = Member("M008", "Henry White")

    print(member1.enrol_in_session(session))
    print(member1.leave_session(session))
    print(member2.leave_session(session))
    print(session.get_summary())
    print()


def test_member_multiple_sessions():
    """Test that one member can attend more than one different session."""
    print_section("Member Multiple Sessions Test")

    yoga = YogaClass()
    hiit = HIITClass()
    trainer1 = Trainer("Emma Wilson", "Yoga")
    trainer2 = Trainer("Sophia Taylor", "HIIT")

    yoga_session = FitnessSession(yoga, "2025-09-14 09:00", trainer1)
    hiit_session = FitnessSession(hiit, "2025-09-14 18:00", trainer2)

    member = Member("M009", "Oliver Green")

    print(member.enrol_in_session(yoga_session))
    print(member.enrol_in_session(hiit_session))
    print(yoga_session.get_summary())
    print()
    print(hiit_session.get_summary())
    print()


def test_class_descriptions():
    """Test inheritance and polymorphism through class descriptions."""
    print_section("Inheritance and Polymorphism Test")

    classes = [YogaClass(), PilatesClass(), HIITClass()]

    for fitness_class in classes:
        print(f"{fitness_class.name}: {fitness_class.class_description()}")

    print()


def main():
    """Run all Southern Shores Fitness test scenarios."""
    test_successful_enrolment()
    test_duplicate_enrolment()
    test_full_session()
    test_remove_member()
    test_member_multiple_sessions()
    test_class_descriptions()


if __name__ == "__main__":
    main()
