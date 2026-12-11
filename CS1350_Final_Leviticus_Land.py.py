# question 1
# function called grade_counts(scores)
# takes a list of numeric scores  and returns a dictionary mapping with each letter grade to the number of scores that fall into that grade category
# regular grade ranges
# only include letter grades that occur
# use .get(key,default) for pattern counting no defualtdict no counter


# make the dictionary
def grade_counts(scores):
    counts = {}
    # look through each score and append it to the right grade
    for score in scores:
        if 90 <= score <= 100:
            counts['A'] = counts.get('A', 0) + 1
        elif 80 <= score <= 89:
            counts['B'] = counts.get('B', 0) + 1
        elif 70 <= score <= 79:
            counts['C'] = counts.get('C', 0) + 1
        elif 60 <= score <= 69:
            counts['D'] = counts.get('D', 0) + 1
        elif 0 <= score <= 59:
            counts['F'] = counts.get('F', 0) + 1
    return counts
print("=== question 1's example ===")

print(grade_counts([92, 82, 71, 88,64,90,55]))

print(grade_counts([100,93]))

print(grade_counts([]))



# question 5    
# recursive function reverse_string(s)
# returns the string s with its characters in reverse order
# recursive no loops
# identify base case with a comment

def reverse_string(s):
    # base case: if the string is empty or has one character return it as is
    if len(s) <= 1:
        return s
    # recursive case: reverse the rest of the string and append the first character at the end
    return reverse_string(s[1:]) + s[0]

print("\n=== question 5's example ===")
print(reverse_string("hello"))
print(reverse_string("abc"))
print(reverse_string(""))
print(reverse_string("a"))




# question 3
# write a function find_prices(text) that returns all prices in text in the order they appear
# a price has the form $d.dd: DOLLar sign followed by digits a dot and two digits
import re

# find all prices in the text using a regular expression
def find_prices(text):
    # dollar sign followed by digits a dot and two digits
    return re.findall(r'\$\d+\.\d{2}', text)

print("\n=== question 3's example ===")
text = "Coffee costs $3.50 Bagel is $2.25 tip is $1 or 15% total with tax $12.00"
print(find_prices(text))



# question 4 
# design a class student
# constructor student(name:str) store the name and start with an empty list of grades
# add_grade(grade) appends grade to the students grade raise value error if grade is less than 0 or greater than 100
# average() returns the average of the student's grades, or 0 if there are no grades
#__len__() returns the number of grades the student has
#__repr__() returns a string student(name: 'name', 3 grades)

#student class
class Student:
    # make a name and string slot
    def __init__(self, name: str):
        self.name = name
        self.grades = []

    # add a grade to the student's list of grades
    def add_grade(self, grade):
        # make sure errors are raised for weird grades
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        # put it in the list if its valid
        self.grades.append(grade)

    def average(self):
        # find the average of the grades
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    # return the number of grades the student has
    def __len__(self):
        return len(self.grades)
    # return a string representation of the student with name and number of grades
    def __repr__(self):
        return f"student(name: '{self.name}', {len(self.grades)} grades)"
    

print("\n=== question 4's example ===")
s = Student("Ann")
s.average()

s.add_grade(95)
s.add_grade(80)
s.add_grade(85)

len(s)
s.average()
print(s)

s.add_grade(105)
s.add_grade(-3)
