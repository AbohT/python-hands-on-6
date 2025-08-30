""""
Employee Shift Manager
You are asked to build a small program to help manage employee work shifts in a company.  
Create a dictionary `shifts` where each key is an employee's name, and the value is a list of the days they are scheduled to work.  
     shifts = {
       "Alice": ["Monday", "Wednesday"],
       "Bob": ["Tuesday", "Thursday"],
       "Charlie": ["Monday", "Friday"]
   }


fucntion signature function add_shift(employee, day):
The  function should 
1. Checks if the employee exists in the dictionary.

 - If they exist, add the new day to their list (only if it’s not already there).

-  If they don’t exist, create a new key for them with the day inside a list.

-  Return the updated dictionary.


2. Write another function get_schedule(day) that:

Returns a list of employees working on that day.
"""

# Global dictionary of shifts
shifts = {
    "Alice": ["Monday", "Wednesday"],
    "Bob": ["Tuesday", "Thursday"],
    "Charlie": ["Monday", "Friday"]
}

# Function to add a shift
def add_shift(employee, day):
    if employee in shifts:
        if day not in shifts[employee]:
            shifts[employee].append(day)
    else:
        shifts[employee] = [day]
    return shifts

# Function to get schedule for a given day
def get_schedule(day):
    return [emp for emp, days in shifts.items() if day in days]


# Example usage
add_shift("Alice", "Tuesday")         # Add a new day for Alice
add_shift("David", "Monday")          # Add a new employee with a shift

print(shifts)                         # Updated dictionary
print(get_schedule("Monday"))         # Employees working on Monday
