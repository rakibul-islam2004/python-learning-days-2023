# Quiz

questions = (
             "Who created Python?: ",
             "What year Python created?: ",
             "Python is tributed to which comedy group?: ",
             "Is the Earth round?: "
             )
options = [["A. Guido van Rissum", "B. Elon Mask", "C. Bill Gates", "D. Mark Zukerburg"],
           ["A. 1989", "B. 1991", "C. 2000", "D. 2016"],
           ["A. Lonely Islaned", "B. Smosh", "C. Monty Python", "D. SNL"],
           ["A. True", "B. False", "C. Sometimes", "D. What's Earth?"]]
answers = ("A", "B", "C", "A")

guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter(A,B,C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("----------------------------------")
print("             RESULTS             ")
print("----------------------------------")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = float(score / len(questions) * 100)
print(f"Your score is: {score}% ")
