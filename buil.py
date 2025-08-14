numbers_str = ["1", "2", "3", "4", "5"]
numbers_int = list(map(int, numbers_str))
print("Converted to int:", numbers_int)

def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(is_even, numbers))
print("Even numbers:", even_numbers)

scores = [85, 92, 78, 96, 87]
print("Max score:", max(scores))
print("Min score:", min(scores))
print("Total score:", sum(scores))
print("Average score:", sum(scores) / len(scores))

names = ["Alice", "Charlie", "Bob", "Diana"]
sorted_names = sorted(names)
print("Sorted names:", sorted_names)

students = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
student_scores = list(zip(students, scores))
print("Student scores:", student_scores)