# Problem 1: Employee Payroll System with Polymorphism (50 points)
# Create an employee payroll system using abstract base classes and polymorphism. Different employee types calculate pay differently.

# Part A: Abstract Employee Class (15 points)
# Create an abstract Employee class with:
# 1. Constructor that takes name and employee_id
# 2. Abstract method calculate_pay() — each subclass computes pay differently
# 3. Abstract method description() — returns a one-line summary of the employee
# 4. Regular method pay_stub() that returns: "[name] (ID: [employee_id]): $[pay]" (calls
#    calculate_pay() internally — this is polymorphism!)
# 5. Static method validate_positive(value, name) that:
#    Returns True if value > 0
#    Raises ValueError with message "[name] must be positive!" otherwise

# Part B: Concrete Employee Classes (25 points)
# Create three classes that inherit from Employee:
# SalariedEmployee:
# Constructor takes: name, employee_id, annual_salary
# Validate salary is positive using the static method
# calculate_pay() returns annual_salary / 24 (paid twice per month)
# description() returns "Salaried: [name]"
# HourlyEmployee:
# Constructor takes: name, employee_id, hourly_rate, hours_worked
# Validate rate and hours are positive
# calculate_pay() returns hourly_rate * hours_worked for the first 40 hours, plus hourly_rate *
# 1.5 * overtime_hours for any hours beyond 40
# description() returns "Hourly: [name]"
# CommissionEmployee:
# Constructor takes: name, employee_id, base_salary, sales, commission_rate
# Validate all values are positive; commission_rate must also be ≤ 1.0
# calculate_pay() returns base_salary + (sales * commission_rate)
# description() returns "Commission: [name]"

# Part C: Payroll Class (10 points)
# Create a Payroll class that:
# 1. Stores a list of employees
# 2. Method add_employee(employee) to add an employee
# 3. Method total_payroll() that returns the sum of all employee pay
# 4. Method print_all_stubs() that prints every employee's pay stub
# 5. Uses polymorphism — doesn't care what type of employee!

from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def calculate_pay(self):
        pass

    @abstractmethod
    def description(self):
        pass

    def pay_stub(self):
        return f"{self.name} (ID: {self.employee_id}): ${self.calculate_pay()}"

    @staticmethod
    def validate_positive(value, name):
        if value > 0:
            return True
        else:
            raise ValueError(f"{name} must be positive!")


class SalariedEmployee(Employee):
    def __init__(self, name, employee_id, annual_salary):
        super().__init__(name, employee_id)
        self.validate_positive(annual_salary, "Annual salary")
        self.annual_salary = annual_salary

    def calculate_pay(self):
        return self.annual_salary / 24

    def description(self):
        return f"Salaried: {self.name}"


class HourlyEmployee(Employee):
    def __init__(self, name, employee_id, hourly_rate, hours_worked):
        super().__init__(name, employee_id)
        self.validate_positive(hourly_rate, "Hourly rate")
        self.validate_positive(hours_worked, "Hours worked")
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        if self.hours_worked <= 40:
            return self.hourly_rate * self.hours_worked
        overtime_hours = self.hours_worked - 40
        return (self.hourly_rate * 40) + (self.hourly_rate * 1.5 * overtime_hours)

    def description(self):
        return f"Hourly: {self.name}"


class CommissionEmployee(Employee):
    def __init__(self, name, employee_id, base_salary, sales, commission_rate):
        super().__init__(name, employee_id)
        self.validate_positive(base_salary, "Base salary")
        self.validate_positive(sales, "Sales")
        self.validate_positive(commission_rate, "Commission rate")
        if commission_rate > 1.0:
            raise ValueError("Commission rate must be <= 1.0")
        self.base_salary = base_salary
        self.sales = sales
        self.commission_rate = commission_rate

    def calculate_pay(self):
        return self.base_salary + (self.sales * self.commission_rate)

    def description(self):
        return f"Commission: {self.name}"


class Payroll:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def total_payroll(self):
        total = 0
        for employee in self.employees:
            total += employee.calculate_pay()
        return total

    def print_all_stubs(self):
        for employee in self.employees:
            print(employee.pay_stub())


if __name__ == "__main__":
    # Create employees
    alice = SalariedEmployee("Alice Johnson", "E001", 84000)
    bob = HourlyEmployee("Bob Smith", "E002", 25.00, 45)
    carol = CommissionEmployee("Carol Davis", "E003", 2000, 50000, 0.05)

    # Test individual employees
    print("Employee Descriptions:")
    for emp in [alice, bob, carol]:
        print(f" {emp.description()}")

    print("\nPay Stubs:")
    for emp in [alice, bob, carol]:
        print(f" {emp.pay_stub()}")

    # Test payroll (polymorphism!)
    payroll = Payroll()
    payroll.add_employee(alice)
    payroll.add_employee(bob)
    payroll.add_employee(carol)
    print(f"\nTotal Payroll: ${payroll.total_payroll():.2f}")

    # Test validation
    print("\nTesting validation:")
    try:
        bad = SalariedEmployee("Bad", "E999", -50000)
    except ValueError as e:
        print(f" Caught: {e}")
    try:
        bad = CommissionEmployee("Bad", "E999", 1000, 5000, 1.5)
    except ValueError as e:
        print(f" Caught: {e}")
        
        
# Problem 2: Music Library with Factory Methods (50 points)
# Description
# Create a music library system using class methods as factory methods, static methods for utilities, and class
# variables for tracking.
# Requirements
# Part A: Song Class (20 points)
# Create a Song class with:
# 1. Constructor that takes: title, artist, duration_seconds (an integer)
# 2. Class variable total_songs that tracks how many songs have been created (starts at 0)
# 3. Instance method display() that returns: "Title - Artist (M:SS)"
# Format duration as minutes:seconds, e.g., 245 seconds → "4:05"
# 4. Class method from_string(cls, s) that parses "Title | Artist | M:SS" and returns a Song
# e.g., "Imagine | John Lennon | 3:07" → Song("Imagine", "John Lennon", 187)
# 5. Class method get_total_songs(cls) that returns total_songs
# 6. Static method format_duration(seconds) that converts seconds to "M:SS" string
# 7. Static method parse_duration(duration_str) that converts "M:SS" to seconds
# Part B: Playlist Class (15 points)
# Create a Playlist class with:
# 1. Class variable total_playlists (starts at 0)
# 2. Constructor that takes name, generates a playlist_id like "PL_001", and initializes an empty song list
# 3. Method add_song(song) to add a song
# 4. Method total_duration() that returns total seconds of all songs
# 5. Method display() that returns a summary: "Playlist: [name] ([count] songs, [M:SS])"
# 6. Class method get_total_playlists(cls) returning the count
# Part C: LibraryManager (15 points)
# Create a LibraryManager class with:
# 1. Static method create_playlist_from_strings(name, song_strings) that:
# Takes a playlist name and a list of song strings (in "Title | Artist | M:SS" format)
# Uses Song.from_string() to create each song
# Returns a complete Playlist
# 2. Static method format_library_report(playlists) that takes a list of Playlist objects and returns
# a formatted report string (see expected output)

class Song:
    total_songs = 0
    
    def __init__(self, title, artist, duration_seconds):
        self.title = title
        self.artist = artist
        self.duration_seconds = duration_seconds
        Song.total_songs += 1

    def display(self):
        return f"{self.title} - {self.artist} ({self.format_duration(self.duration_seconds)})"

    @classmethod
    def from_string(cls, s):
        title, artist, duration_str = [x.strip() for x in s.split("|")]
        duration_seconds = cls.parse_duration(duration_str)
        return cls(title, artist, duration_seconds)

    @classmethod
    def get_total_songs(cls):
        return cls.total_songs

    @staticmethod
    def format_duration(seconds):
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}:{secs:02d}"

    @staticmethod
    def parse_duration(duration_str):
        minutes, secs = [int(x) for x in duration_str.split(":")]
        return minutes * 60 + secs


class Playlist:
    total_playlists = 0

    def __init__(self, name):
        Playlist.total_playlists += 1
        self.playlist_id = f"PL_{Playlist.total_playlists:03d}"
        self.name = name
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def total_duration(self):
        return sum(song.duration_seconds for song in self.songs)

    def display(self):
        count = len(self.songs)
        duration = Song.format_duration(self.total_duration())
        return f"Playlist: {self.name} ({count} songs, {duration})"

    @classmethod
    def get_total_playlists(cls):
        return cls.total_playlists


class LibraryManager:
    @staticmethod
    def create_playlist_from_strings(name, song_strings):
        playlist = Playlist(name)
        for s in song_strings:
            playlist.add_song(Song.from_string(s))
        return playlist

    @staticmethod
    def format_library_report(playlists):
        return "\n".join(playlist.display() for playlist in playlists)


# Test your code
if __name__ == "__main__":
    # Test Song creation
    s1 = Song("Bohemian Rhapsody", "Queen", 354)
    s2 = Song("Imagine", "John Lennon", 187)
    print("Individual Songs:")
    print(f" {s1.display()}")
    print(f" {s2.display()}")

    # Test factory method
    s3 = Song.from_string("Hotel California | Eagles | 6:31")
    print(f" {s3.display()}")

    # Test static methods
    print(f"\nFormat 245 seconds: {Song.format_duration(245)}")
    print(f"Parse '4:05': {Song.parse_duration('4:05')} seconds")

    # Test Playlist
    playlist = Playlist("Classic Rock")
    playlist.add_song(s1)
    playlist.add_song(s2)
    playlist.add_song(s3)
    print(f"\n{playlist.display()}")

    # Test LibraryManager
    chill_songs = [
        "Weightless | Marconi Union | 8:09",
        "Electra | Airstream | 5:51",
        "Mellomaniac | DJ Shah | 7:34"
    ]
    chill = LibraryManager.create_playlist_from_strings("Chill Vibes", chill_songs)
    print(f"{chill.display()}")

    # Test report
    print(f"\n{LibraryManager.format_library_report([playlist, chill])}")

    # Test counts
    print(f"Total songs created: {Song.get_total_songs()}")
    print(f"Total playlists created: {Playlist.get_total_playlists()}")
    
# Problem 3: Smart GradeBook with Operator Overloading (50 points)
# Description
# Create a GradeBook class that behaves like a Python built-in container and supports arithmetic and
# comparison operators. This problem tests your understanding of magic methods from Lecture 6.
# Requirements
# Part A: Display and Container Protocol (20 points)
# Create a GradeBook class with:
# 1. Constructor that takes course_name and initializes an empty internal dictionary mapping student
# names (strings) to grades (floats)
# 2. __str__ that returns: "GradeBook: [course_name] ([count] students)"
# 3. __repr__ that returns: "GradeBook('[course_name]')"
# 4. __len__ that returns the number of students
# 5. __getitem__(self, student) that returns the student's grade (raise KeyError if not found)
# 6. __setitem__(self, student, grade) that stores the grade; raise ValueError if grade is not
# between 0 and 100
# 7. __contains__(self, student) that returns True if the student has a grade
# 8. __iter__ that allows iterating over student names
# 9. __bool__ that returns True if the gradebook has any students
# Part B: Arithmetic Operations (15 points)
# Add these magic methods:
# 1. __add__(self, other) — merges two gradebooks into a new one. If a student appears in both, keep
# the higher grade. The new gradebook's course name should be "[name1] + [name2]".
# 2. __iadd__(self, other) — in-place merge (gb1 += gb2). Same rule: keep the higher grade. Returns
# self.
# 3. __mul__(self, factor) — returns a new GradeBook where every grade is multiplied by factor
# (capped at 100). This is useful for applying a curve. Course name becomes "[name] (curved)".
# Part C: Comparison Operations (15 points)
# Add these magic methods that compare gradebooks by their class average (mean of all grades):
# 1. __eq__ — equal averages (within 0.01 tolerance)
# 2. __lt__ — lower average
# 3. __le__ — lower or equal average
# 4. Also add a property average that returns the mean grade (or 0.0 if empty)
# Make gradebooks sortable!

class GradeBook:
    def __init__(self, course_name):
        self.course_name = course_name
        self.grades = {}

    def __str__(self):
        return f"GradeBook: {self.course_name} ({len(self)} students)"

    def __repr__(self):
        return f"GradeBook('{self.course_name}')"

    def __len__(self):
        return len(self.grades)

    def __getitem__(self, student):
        return self.grades[student]

    def __setitem__(self, student, grade):
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100")
        self.grades[student] = grade

    def __contains__(self, student):
        return student in self.grades

    def __iter__(self):
        return iter(self.grades)

    def __bool__(self):
        return bool(self.grades)

    @property
    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def __add__(self, other):
        if not isinstance(other, GradeBook):
            return NotImplemented
        combined = GradeBook(f"{self.course_name} + {other.course_name}")
        for student, grade in self.grades.items():
            combined[student] = grade
        for student, grade in other.grades.items():
            if student not in combined or grade > combined[student]:
                combined[student] = grade
        return combined

    def __iadd__(self, other):
        if not isinstance(other, GradeBook):
            return NotImplemented
        for student, grade in other.grades.items():
            if student not in self or grade > self[student]:
                self[student] = grade
        return self

    def __mul__(self, factor):
        curved = GradeBook(f"{self.course_name} (curved)")
        for student, grade in self.grades.items():
            curved[student] = round(min(100, grade * factor), 10)
        return curved

    def __eq__(self, other):
        if not isinstance(other, GradeBook):
            return NotImplemented
        return abs(self.average - other.average) <= 0.01

    def __lt__(self, other):
        if not isinstance(other, GradeBook):
            return NotImplemented
        return self.average < other.average

    def __le__(self, other):
        if not isinstance(other, GradeBook):
            return NotImplemented
        return self.average <= other.average or abs(self.average - other.average) <= 0.01


# Test your code
if __name__ == "__main__":
    # === Part A: Display and Container ===
    print("=== Part A: Container Protocol ===")
    cs101 = GradeBook("CS 101")
    cs101["Alice"] = 92
    cs101["Bob"] = 78
    cs101["Carol"] = 88
    cs101["David"] = 95

    print(cs101)
    print(repr(cs101))
    print(f"Alice's grade: {cs101['Alice']}")
    print(f"Bob enrolled? {'Bob' in cs101}")
    print(f"Eve enrolled? {'Eve' in cs101}")
    print(f"Class size: {len(cs101)}")
    print("Students:")
    for student in cs101:
        print(f" {student}: {cs101[student]}")

    empty = GradeBook("Empty")
    print(f"cs101 has students? {bool(cs101)}")
    print(f"empty has students? {bool(empty)}")

    print("\nValidation test:")
    try:
        cs101["Eve"] = 150
    except ValueError as e:
        print(f" Caught: {e}")

    # === Part B: Arithmetic ===
    print("\n=== Part B: Arithmetic ===")
    math201 = GradeBook("Math 201")
    math201["Alice"] = 85
    math201["Bob"] = 90
    math201["Eve"] = 76

    combined = cs101 + math201
    print(f"\n{combined}")
    print("Merged grades:")
    for student in combined:
        print(f" {student}: {combined[student]}")

    curved = math201 * 1.1
    print(f"\n{curved}")
    print("Curved grades:")
    for student in curved:
        print(f" {student}: {curved[student]}")

    big_curve = math201 * 1.5
    print(f"\nBig curve — Bob's grade: {big_curve['Bob']}")

    # === Part C: Comparisons ===
    print("\n=== Part C: Comparisons ===")
    print(f"CS 101 average: {cs101.average:.2f}")
    print(f"Math 201 average: {math201.average:.2f}")
    print(f"CS 101 == Math 201? {cs101 == math201}")
    print(f"Math 201 < CS 101? {math201 < cs101}")
    print(f"Math 201 <= CS 101? {math201 <= cs101}")

    classes = [math201, cs101, curved]
    classes.sort()
    print("\nSorted by average:")
    for gb in classes:
        print(f" {gb} — avg: {gb.average:.2f}")

# Expected Output
# === Part A: Container Protocol ===
# GradeBook: CS 101 (4 students)
# GradeBook('CS 101')
# Alice's grade: 92
# Bob enrolled? True
# Eve enrolled? False
# Class size: 4
# Students:
# Alice: 92
# Bob: 78
# Carol: 88
# David: 95
# cs101 has students? True
# empty has students? False
# Validation test:
# Caught: Grade must be between 0 and 100
# === Part B: Arithmetic ===
# GradeBook: CS 101 + Math 201 (5 students)
# Merged grades:
# Alice: 92
# Bob: 90
# Carol: 88
# David: 95
# Eve: 76
# GradeBook: Math 201 (curved) (3 students)
# Curved grades:
# Alice: 93.5
# Bob: 99.0
# Eve: 83.6
# Big curve — Bob's grade: 100
# === Part C: Comparisons ===
# CS 101 average: 88.25
# Math 201 average: 83.67
# CS 101 == Math 201? False
# Math 201 < CS 101? True
# Math 201 <= CS 101? True
# Sorted by average:
# GradeBook: Math 201 (3 students) — avg: 83.67
# GradeBook: CS 101 (4 students) — avg: 88.25
# GradeBook: Math 201 (curved) (3 students) — avg: 92.03