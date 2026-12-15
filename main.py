scores = {}

while True:
    subject = str(input("Enter your subject: "))
    if subject == "stop":
        break

    grade = float(input("Enter your ratings: "))

    if subject in scores:
        scores[subject].append(grade)
    else:
        scores[subject] = [grade]
    print("Your scores:")
    print(scores)

print("Your scores:")
print(scores)

average_subject = input("Which subject do you want to see the average grade for?: ")

if average_subject in scores:
    average_score = sum(scores[average_subject]) / len(scores[average_subject])
    print(f"Your average score for {average_subject}: {average_score}")
else:
    print("Such an item was not found. Check the name or add ratings first.")

