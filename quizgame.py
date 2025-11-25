def load_quiz(filename):
    questions = []
    with open(filename, "r") as file:
        lines = file.readlines()

    i = 0
    while i < len(lines):

        if lines[i].strip() == "":
            i += 1
            continue

        question = lines[i].strip()
        option1 = lines[i+1].strip()
        option2 = lines[i+2].strip()
        option3 = lines[i+3].strip()
        option4 = lines[i+4].strip()
        answer = lines[i+5].strip()

        questions.append({
            "question": question,
            "options": [option1, option2, option3, option4],
            "answer": answer
        })

        i += 6

    return questions


def play_quiz():
    print("\n===== QUIZ GAME =====\n")

    questions = load_quiz("quiz.txt")
    score = 0

    for q in questions:
        print(q["question"])
        print("1.", q["options"][0])
        print("2.", q["options"][1])
        print("3.", q["options"][2])
        print("4.", q["options"][3])

        user_answer = input("Enter your answer (1-4): ")

        if user_answer == q["answer"]:
            print("✔ Correct!\n")
            score += 1
        else:
            print("✘ Wrong! Correct answer was:", q["answer"], "\n")

    print("Your final score is:", score, "/", len(questions))


play_quiz()
