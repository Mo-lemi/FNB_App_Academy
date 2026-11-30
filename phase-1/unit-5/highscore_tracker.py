#Unit 5 Challenge Task: High Score Tracker


while True:
    score_input = input("Enter a game score: ")
    cleaned_input = score_input.strip().lower()

    if cleaned_input == "stop":
        print("Game session ended!")
        break

    score = int(cleaned_input)

    if score > 100:
        print("Wow! That's a new high score!")
    else:
        print("Good try, keep playing!")
