# ============================================================
# 🏥 MEDICINE QUEST: SAVE THE PATIENT! 🏥
# A fun Biology quiz game for young doctors (and coders!)
# ============================================================

# --- SETUP: Meet the patient! ---
# You can change this name to your friend's name!
patient_name = "Rahul"

# This counts how many locks we have opened
score = 0

# Total number of locks on the medicine cabinet
total_locks = 10

# ============================================================
# THE STORY BEGINS!
# ============================================================
print("=" * 55)
print("  🏥  MEDICINE QUEST: SAVE THE PATIENT!  🏥")
print("=" * 55)
print()
print(f"  Arre! {patient_name} bimar hai! 🤒")
print("  Use theek karne ke liye dawai chahiye.")
print()
print("  The medicine cabinet has 10 DIGITAL LOCKS!")
print("  Answer all 10 Biology questions to unlock it.")
print("  Chalo doctor, let's GO! 💪")
print("=" * 55)
print()

# ============================================================
# THE 10 QUESTIONS - Each one is a lock on the cabinet!
# Format: [question_text, correct_answer, hint]
# You can change these questions anytime!
# ============================================================
questions = [
    # [ "Question?",  "correct answer",  "hint for wrong answers" ]
    ["Lock 1 🔒 | How many bones are in the adult human body?",
     "206",
     "Hint: It's more than 200!"],

    ["Lock 2 🔒 | Which organ pumps blood all over our body?",
     "heart",
     "Hint: You feel it beating in your chest! ❤️"],

    ["Lock 3 🔒 | How many lungs do humans have?",
     "2",
     "Hint: One on the left, one on the right!"],

    ["Lock 4 🔒 | What do we call the bones that protect our brain?",
     "skull",
     "Hint: It's the bony structure of your head!"],

    ["Lock 5 🔒 | Which sense organ do we use to smell things?",
     "nose",
     "Hint: It sits right in the middle of your face! 👃"],

    ["Lock 6 🔒 | What is the biggest organ on the outside of our body?",
     "skin",
     "Hint: It covers your entire body!"],

    ["Lock 7 🔒 | Which part of the plant makes food using sunlight?",
     "leaves",
     "Hint: They are usually green and flat! 🍃"],

    ["Lock 8 🔒 | How many chambers does the human heart have?",
     "4",
     "Hint: Two on top, two on bottom!"],

    ["Lock 9 🔒 | What do we call the pipe that carries food to our stomach?",
     "food pipe",
     "Hint: It connects your mouth to your tummy! Also called esophagus."],

    ["Lock 10 🔒 | Which gas do humans breathe IN to stay alive?",
     "oxygen",
     "Hint: Trees give us this gas! 🌳"],
]

# ============================================================
# THE GAME LOOP - Go through each question one by one
# ============================================================

# 'question_number' keeps track of which question we are on
# We use enumerate to get both the number and the question
for question_number, question_data in enumerate(questions, start=1):

    # Unpack the question data into separate variables
    question_text = question_data[0]   # The question
    correct_answer = question_data[1]  # The right answer
    hint_text = question_data[2]       # A helpful hint

    # Show the patient's status at the start of each question
    locks_left = total_locks - score
    print(f"\n  🔐 Locks remaining: {locks_left} | {patient_name} needs you!")
    print(f"\n  ❓ {question_text}")

    # --- RETRY LOOP: Keep asking until the right answer is given ---
    # 'answered_correctly' is False until the student gets it right
    answered_correctly = False

    while not answered_correctly:

        # Ask the student to type their answer
        answer = input("\n  Your answer: ").strip().lower()

        # Check if the answer matches the correct one
        # .lower() makes sure "Heart" and "heart" are both accepted!
        if answer == correct_answer.lower():

            # 🎉 CORRECT! Add 1 to the score
            score = score + 1

            # How many locks are still left to open?
            remaining = total_locks - score

            print()
            print("  ✅ SAHI JAWAB! Arre wah, you genius doctor! 🌟")

            # Show a different message depending on how many locks are left
            if remaining > 0:
                print(f"  💊 Medicine mil rahi hai... {remaining} locks still to go!")
            else:
                print(f"  💊 LAST LOCK OPEN! Medicine cabinet khul gayi! 🎊")

            # Mark as answered so we exit the while loop
            answered_correctly = True

        else:
            # ❌ WRONG ANSWER - Give a hint and let them try again!
            print()
            print("  ❌ Oho! Galat jawab. Try again to save the patient! 🏥")
            print(f"  💡 {hint_text}")

    # A small separator between questions for readability
    print("  " + "-" * 45)

# ============================================================
# MISSION ACCOMPLISHED! - Only reached when all 10 are correct
# ============================================================

print()
print()
print("  " + "★" * 51)
print()
print(r"         .trophy.         ")
print(r"       ___________        ")
print(r"      '._==_==_=_.'       ")
print(r"      .-\:      /-.       ")
print(r"     | (|:.     |) |      ")
print(r"      '-|:.     |-'       ")
print(r"        \::.    /         ")
print(r"    jgs  '::. .'          ")
print(r"      ) _'---'_ (         ")
print(r"     _'---` `---'_        ")
print(r"    '--- ---`--- ---'     ")
print()
print("       🎉  MISSION ACCOMPLISHED!  🎉")
print()
print("  " + "★" * 51)
print()
print(f"  Wah wah! You opened ALL 10 locks! 🔓🔓🔓")
print()
print(f"  💊 The medicine reached {patient_name} in time!")
print(f"  🏃 {patient_name} ab bilkul theek hai...")
print(f"  ⚽ ...aur bahar khel raha hai! Yippee! 🎈")
print()
print(f"  🩺 DR. YOU saved the day with a PERFECT score: {score}/{total_locks}!")
print()
print("  You are not just a student — you are a SUPERSTAR DOCTOR! 🌟")
print()
print("  " + "★" * 51)
