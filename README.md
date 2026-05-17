# Southern Shores Fitness
**GithubLink:**  https://github.com/AbuBakar-Kamara/Southern-Shores-Fitness-Assignment-1.git

**Student Name:** Abubakar Kamara  
**Course:** COMP 1023 / COMP 1048 Object Oriented Programming  
**Assignment:** Basic Programming - Southern Shores Fitness

## Project Overview

This project is an object-oriented Python solution for managing Southern Shores Fitness class sessions.

The system manages:

- fitness class types such as Yoga, Pilates, and HIIT
- scheduled class sessions
- trainers
- gym members
- member enrolment
- member removal
- duplicate enrolment prevention
- session capacity limits
- session summaries

## Object-Oriented Design

The project is separated into multiple files, with each major class placed in its own file.

| File | Purpose |
|---|---|
| `fitness_class.py` | Parent class for all fitness class types |
| `yoga_class.py` | Yoga child class |
| `pilates_class.py` | Pilates child class |
| `hiit_class.py` | HIIT child class |
| `trainer.py` | Trainer class |
| `member.py` | Member class |
| `fitness_session.py` | Scheduled session and enrolment rule controller |
| `main.py` | Test scenarios and program demonstration |

## OOP Concepts Used

### Classes and Objects

The solution uses separate classes for fitness class types, trainers, members, and sessions.

### Encapsulation

Attributes are protected using underscore naming, such as `_name`, `_max_members`, and `_enrolled_members`.
The internal enrolled member list is not returned directly. Instead, the `enrolled_members` property returns a tuple, which prevents external code from directly modifying the session's enrolment list.

### Properties

The project uses property methods for controlled access to attributes. Setters validate important values such as names, member IDs, capacity, and session date/time.

### Inheritance

`YogaClass`, `PilatesClass`, and `HIITClass` inherit from the parent `FitnessClass`.

### Polymorphism

Each child class overrides the `class_description()` method to provide its own description.

### Helper Methods

The `FitnessSession` class includes helper methods such as `_is_member_enrolled()` and `_format_member_list()` to keep the enrolment logic clean and readable.

## Enrolment Responsibility

A `Member` initiates enrolment by calling:

```python
member.enrol_in_session(session)
```

The `FitnessSession` object enforces the rules because it owns the enrolled member list and knows the maximum class capacity.

This design keeps the enrolment rules inside the class that has the correct responsibility.

## Test Scenarios

The `main.py` file includes tests for:

1. successful enrolment
2. duplicate enrolment rejection
3. full session rejection
4. removing an enrolled member
5. removing a member who is not enrolled
6. one member attending multiple different sessions
7. inheritance and polymorphism through class descriptions

## How to Run

Open the project folder in PyCharm or another Python IDE and run:

```bash
python main.py
```

## Expected Behaviour

The program prints headings for each test and shows whether each enrolment or removal attempt was accepted or rejected. It also prints session summaries showing:

- fitness class name
- scheduled date and time
- trainer
- enrolled members
- current enrolment count and maximum capacity

## Version Control Guidance

This project should be submitted through the GitHub Classroom repository provided by the course.

Suggested commit sequence:

```bash
git add .
git commit -m "Create base fitness class and child class types"
git commit -m "Add trainer and member classes"
git commit -m "Add fitness session enrolment rules"
git commit -m "Add main test scenarios"
git commit -m "Add README documentation"
```

Avoid making only one very large commit if possible. Use meaningful commits that show development progress.

## Video Overview Notes

The video should be 4-10 minutes and should explain:

1. the purpose of the program
2. the class structure
3. how enrolment works
4. who initiates enrolment and why
5. the hardest part of the assignment
6. what test scenarios were included
7. a short program demonstration

## Student Declaration

This project is prepared by me as academic submission and demonstrates an object-oriented solution for the Southern Shores Fitness assignment.
