# =============================================================================
# PROJECT 4 — THE GENERAL KNOWLEDGE QUIZ
# DecodeLabs Industrial Training | Batch 2026
# Author : Sneha Haseja
# Core Focus : Control Flow · State Management · Input Sanitization
# Architecture: IPOS (Input → Process → Output → Storage)
# =============================================================================

import random  

questions = [
    {
        "question" : "What is the capital of France?",
        "answers"  : ["paris"],
        "display"  : "Paris"
    },
    {
        "question" : "How many continents are there on Earth?",
        "answers"  : ["7", "seven"],         
        "display"  : "7"
    },
    {
        "question" : "What is the largest planet in our Solar System?",
        "answers"  : ["jupiter"],
        "display"  : "Jupiter"
    },
]

random.shuffle(questions)  


score = 0 


print("=" * 54)
print("       WELCOME TO THE GENERAL KNOWLEDGE QUIZ")
print("      Build: 2026 | Programmed by: Sneha Haseja")
print("=" * 54)
print("    Answer all 3 questions. Type your answer and")
print("    press Enter. Spelling matters, but NOT case.\n")


for q_num, q in enumerate(questions, start=1):

    answer = input(f"Q{q_num}: {q['question']} → ")

    answer = answer.strip().lower()

    if answer in q["answers"]:
        score += 1                                       
        print(f"✔  Correct! The answer is {q['display']}.\n")
    else:
        print(f"✘  Incorrect. The correct answer is: {q['display']}\n")  


total = len(questions)  

print("=" * 54)
print("                    QUIZ COMPLETE")
print("=" * 54)
print(f"  Your Final Score : {score} / {total}")


if score == total:
    print("  Performance: EXCELLENT — Perfect score!")
elif score >= total - 1:
    print("  Performance: GOOD — Well done!")
elif score >= 1:
    print("  Performance: FAIR — Keep practicing.")
else:
    print("  Performance: NEEDS IMPROVEMENT — Review and retry.")

print("=" * 54)
