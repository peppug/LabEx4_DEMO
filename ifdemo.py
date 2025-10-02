#if demo





subj1grade = int(input("Enter grade for subject 1: "))
subj2grade = int(input("Enter grade for subject 2: "))
subj3grade = int(input("Enter grade for subject 3: "))
subj4grade = int(input("Enter grade for subject 4: "))
subj5grade = int(input("Enter grade for subject 5: "))

average = (subj1grade + subj2grade + subj3grade + subj4grade +subj5grade) / 5

print(f"your average grade is: {average}")

if average >= 90:
    print("you are excellent ")
if average >= 70:
        print("you pass")
else :
        print("you fail")
