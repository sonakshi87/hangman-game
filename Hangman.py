import random
import json
import os

# SCOREBOARD

score_file = "hangman_scores.json"

scores = {
    "games_played": 0,
    "wins": 0,
    "losses": 0,
    "current_streak": 0,
    "best_streak": 0
}

if os.path.exists(score_file):
    try:
        file = open(score_file, "r")
        scores = json.load(file)
        file.close()
    except:
        print("Starting a new scoreboard!")


# WORDS AND HINTS

words = {
    "movies": {
        "threeidiots": "Three engineering students challenge the education system.",
        "ourlittlesister": "Three sisters welcome their younger half-sister.",
        "goodwillhunting": "A genius janitor discovers his potential with the help of a therapist."
    },

    "technology": {
        "python": "A programming language.",
        "keyboard": "An input device.",
        "algorithm": "A step-by-step problem-solving method.",
        "computer": "An electronic device used to process information."
    },

    "sports": {
        "badminton": "A racket sport played with a shuttlecock.",
        "cricket": "A bat-and-ball game played between two teams.",
        "hockey": "A sport played with sticks and a ball.",
        "basketball": "A game played by throwing a ball into a hoop."
    },

    "places": {
        "zanskar": "A remote valley in Ladakh.",
        "khimsar": "A desert village in Rajasthan.",
        "gokarna": "A beach town in Karnataka.",
        "kathmandu": "The capital city of Nepal."
    }
}


# HANGMAN STAGES

stages = [
    """_ _ _ _
       |   |
       |
       |
       |
      _|_""",

    """_ _ _ _
       |   |
       O
       |
       |
      _|_""",

    """_ _ _ _
       |   |
       O
      /|
       |
      _|_""",

    """_ _ _ _
       |   |
       O
      /|\\
       |
      _|_""",

    """_ _ _ _
       |   |
       O
      /|\\
      /
      _|_""",

    """_ _ _ _
       |   |
       O
      /|\\
      / \\
      _|_"""
]


# MAIN GAME

while True:

    print("\n------------WELCOME TO HANGMAN-------------\n")

    print("Guess the hidden word!\n")
    print("Choose a category and start playing!\n")

    # CATEGORY SELECTION

    print("Choose your category:\n")
    print("1. Movies")
    print("2. Technology")
    print("3. Sports")
    print("4. Places\n")

    while True:

        n = input("Choose a category (1-4): ")

        if n == "1":
            category = "movies"
            break

        elif n == "2":
            category = "technology"
            break

        elif n == "3":
            category = "sports"
            break

        elif n == "4":
            category = "places"
            break

        else:
            print("INVALID CHOICE!")

    # DIFFICULTY SELECTION

    print("\nChoose difficulty:\n")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard\n")

    while True:

        level = input("Choose difficulty (1-3): ")

        if level == "1":
            difficulty = "Easy"
            min_length = 3
            max_length = 6
            max_attempts = 8
            break

        elif level == "2":
            difficulty = "Medium"
            min_length = 7
            max_length = 9
            max_attempts = 6
            break

        elif level == "3":
            difficulty = "Hard"
            min_length = 10
            max_length = 100
            max_attempts = 5
            break

        else:
            print("INVALID CHOICE!")

    # SELECTING A WORD

    available_words = []

    for w in words[category]:

        if min_length <= len(w) <= max_length:
            available_words.append(w)

    if len(available_words) == 0:
        print("No words available for this difficulty!")
        continue

    word = random.choice(available_words)
    hint = words[category][word]

    print("\nDifficulty:", difficulty)
    print("You have", max_attempts, "incorrect guesses.")
    print("You can use a maximum of 2 hints.")
    print("Each hint costs one incorrect attempt.")

    print("\nNo. of letters:", len(word))

    guesses = []
    wrong_guesses = 0
    hints_used = 0

    # GAMEPLAY

    while True:

        print("\nWord: ", end="")

        for letter in word:

            if letter in guesses:
                print(letter, end=" ")

            else:
                print("_", end=" ")

        print("\n")

        print("Wrong attempts:", wrong_guesses)
        print("Hints remaining:", 2 - hints_used)

        guess = input("Guess a letter (or type hint): ").lower()

        # HINT SYSTEM

        if guess == "hint":

            if hints_used < 2 and wrong_guesses < max_attempts:

                hints_used += 1
                wrong_guesses += 1

                print("\nYour hint:", hint)
                print("One incorrect attempt deducted!")

                print(stages[min(wrong_guesses, len(stages) - 1)])

            else:
                print("No hints available!")

            continue

        # INPUT VALIDATION

        if len(guess) != 1 or not guess.isalpha():

            print("Please enter a single alphabet!")
            continue

        if guess in guesses:

            print("Already guessed!")
            continue

        guesses.append(guess)

        # CHECKING THE GUESS

        if guess in word:

            print("Correct guess!")

        else:

            print("Incorrect guess!")
            wrong_guesses += 1

            print(stages[min(wrong_guesses, len(stages) - 1)])

        # WIN CONDITION

        won = True

        for letter in word:

            if letter not in guesses:
                won = False
                break

        if won:

            print("\nYOU WON!")
            print("The word is:", word)

            scores["games_played"] += 1
            scores["wins"] += 1
            scores["current_streak"] += 1

            if scores["current_streak"] > scores["best_streak"]:
                scores["best_streak"] = scores["current_streak"]

            break

        # LOSS CONDITION

        if wrong_guesses >= max_attempts:

            print("\nYOU LOST!")
            print("The word is:", word)

            scores["games_played"] += 1
            scores["losses"] += 1
            scores["current_streak"] = 0

            break

    # SAVING SCOREBOARD

    file = open(score_file, "w")
    json.dump(scores, file, indent=4)
    file.close()

    # DISPLAYING SCOREBOARD

    print("\n------------ SCOREBOARD ------------")

    print("Games played:", scores["games_played"])
    print("Games won:", scores["wins"])
    print("Games lost:", scores["losses"])

    if scores["games_played"] > 0:

        win_percentage = (scores["wins"] / scores["games_played"]) * 100

    else:
        win_percentage = 0

    print("Win percentage:", round(win_percentage, 2), "%")
    print("Current winning streak:", scores["current_streak"])
    print("Highest winning streak:", scores["best_streak"])

    print("------------------------------------")

    # PLAY AGAIN

    while True:

        again = input("\nWould you like to play again? (yes/no): ").lower()

        if again == "yes" or again == "y":
            break

        elif again == "no" or again == "n":

            print("\nTHANKS FOR PLAYING!")
            exit()

        else:

            print("Please enter yes or no!")