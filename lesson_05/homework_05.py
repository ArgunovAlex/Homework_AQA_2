# Given list of tuples (name, surname, age, profession, City location)
# 1 - Add your new record o the beginning of the given list
# 2 - In modified list swap elements with indexes 1 and 5 (1<->5). Print result
# 3 - check that all people in modified list with records indexes 6, 10, 13
#   have age >=30. Print condition check result

people_records = [
  ('John', 'Doe', 28, 'Engineer', 'New York'),
  ('Alice', 'Smith', 35, 'Teacher', 'Los Angeles'),
  ('Bob', 'Johnson', 45, 'Doctor', 'Chicago'),
  ('Emily', 'Williams', 30, 'Artist', 'San Francisco'),
  ('Michael', 'Brown', 22, 'Student', 'Seattle'),
  ('Sophia', 'Davis', 40, 'Lawyer', 'Boston'),
  ('David', 'Miller', 33, 'Software Developer', 'Austin'),
  ('Olivia', 'Wilson', 27, 'Marketing Specialist', 'Denver'),
  ('Daniel', 'Taylor', 38, 'Architect', 'Portland'),
  ('Grace', 'Moore', 25, 'Graphic Designer', 'Miami'),
  ('Samuel', 'Jones', 50, 'Business Consultant', 'Atlanta'),
  ('Emma', 'Hall', 31, 'Chef', 'Dallas'),
  ('William', 'Clark', 29, 'Financial Analyst', 'Houston'),
  ('Ava', 'White', 42, 'Journalist', 'San Diego'),
  ('Ethan', 'Anderson', 36, 'Product Manager', 'Phoenix')
]
# 1 Додаємо новий запис на початок списку (індекс 0)
new_record = ("Alex", "Argunov", 26, "QA Manual", "Kharkiv")
people_records.insert(0, new_record)

# 2 Обмінюємо місцями елементи з індексами 1 і 5
people_records[1], people_records[5] = people_records[5], people_records[1]

print("=== Модифікований список після обміну елементів (1 <-> 5) ===")
for idx, record in enumerate(people_records):
    print(f"Індекс {idx}: {record}")

# 3 Перевіряємо, чи всі люди за індексами 6, 10, 13 мають вік >= 30
target_indexes = [6, 10, 13]
check_result = all(people_records[i][2] >= 30 for i in target_indexes)

print("\n=== Перевірка віку для індексів 6, 10, 13 ===")
for i in target_indexes:
    name, surname, age, _, _ = people_records[i]
    print(f"Індекс {i}: {name} {surname}, вік: {age}")

print(
    f"\nРезультат перевірки (чи всі мають вік >= 30): {check_result}"
)