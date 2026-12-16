import numpy as np


def generate_session_data(num_students=22, seed=42):
    """Генерирует массив студентов, список дисциплин и матрицу оценок (1–10)."""
    np.random.seed(seed)

    subjects = [
        "Математика",
        "Физика",
        "Программирование",
        "История",
        "Английский язык",
    ]
    num_subjects = len(subjects)

    students = np.array([f"Студент_{i:02d}" for i in range(1, num_students + 1)])

    possible_grades = np.arange(1, 11)

    probabilities = [0.01, 0.03, 0.05, 0.09, 0.12, 0.18, 0.20, 0.16, 0.10, 0.06]

    grades = np.random.choice(
        a=possible_grades,
        size=(num_students, num_subjects),
        p=probabilities,
    )

    return students, subjects, grades


students, subjects, grades = generate_session_data(num_students=22, seed=42)
num_students = len(students)

print("=== ИСХОДНАЯ ТАБЛИЦА ОЦЕНОК (10-БАЛЛЬНАЯ ШКАЛА) ===")
header = f"{'Студент':<12} | " + " | ".join([f"{subj[:8]:<8}" for subj in subjects])
print(header)
print("-" * len(header))

for i in range(num_students):
    row_str = " | ".join([f"{grade:<8}" for grade in grades[i]])
    print(f"{students[i]:<12} | {row_str}")
print("\n")


student_averages = np.mean(grades, axis=1)

max_avg = np.max(student_averages)
min_avg = np.min(student_averages)

best_students = students[student_averages == max_avg]
worst_students = students[student_averages == min_avg]

print("=== АНАЛИТИКА ПО СТУДЕНТАМ ===")
for student, avg in zip(students, student_averages):
    print(f"{student}: средний балл = {avg:.2f}")

print(f"\nЛучший результат ({max_avg:.2f} из 10): {', '.join(best_students)}")
print(f"Худший результат ({min_avg:.2f} из 10): {', '.join(worst_students)}\n")


subject_averages = np.mean(grades, axis=0)

easiest_idx = np.argmax(subject_averages)
hardest_idx = np.argmin(subject_averages)

print("=== АНАЛИТИКА ПО ПРЕДМЕТАМ ===")
for subj, avg in zip(subjects, subject_averages):
    print(f"{subj:<18}: средний балл = {avg:.2f}")

print(
    f"\nСамый простой предмет: {subjects[easiest_idx]} ({subject_averages[easiest_idx]:.2f})"
)
print(
    f"Самый сложный предмет: {subjects[hardest_idx]} ({subject_averages[hardest_idx]:.2f})\n"
)


is_excellent = student_averages >= 8.0

is_good = (student_averages >= 6.5) & (student_averages < 8.0)

weights = np.zeros(num_students, dtype=float)
weights[is_good] = 1.0
weights[is_excellent] = 1.5

total_weights = np.sum(weights)

recipients_count = np.count_nonzero(weights)

target_avg_scholarship = 300
total_fund = recipients_count * target_avg_scholarship

print("=== РАСПРЕДЕЛЕНИЕ СТИПЕНДИАЛЬНОГО ФОНДА ===")
print(f"Получателей стипендии: {recipients_count} из {num_students} чел.")
print(f"Общий фонд: {total_fund} руб.")

if total_weights > 0:
    base_scholarship = total_fund / total_weights

    scholarships = weights * base_scholarship

    actual_avg = np.mean(scholarships[scholarships > 0])

    print(f"Базовая стипендия (балл 6.5–7.99): {base_scholarship:.2f} руб.")
    print(f"Повышенная стипендия (балл >= 8.0): {base_scholarship * 1.5:.2f} руб.")
    print(f"Средняя стипендия по получателям: {actual_avg:.2f} руб.\n")

    for i in range(num_students):
        if scholarships[i] > 0:
            status = "Отличник (>= 8.0)" if is_excellent[i] else "Хорошист (6.5–7.99)"
            print(
                f"{students[i]} [{status:<19}] (ср. балл {student_averages[i]:.2f}) — начислено: {scholarships[i]:.2f} руб."
            )
else:
    print("В этой сессии никто не набрал средний балл 6.5 и выше. Фонд не распределен.")
