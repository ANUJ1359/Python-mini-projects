import random
import time

def play_game():
    num = random.randint(1, 100)
    chances = 5

    print("\n🎲✨ Welcome to the Random Number Guessing Game ✨🎲")
    time.sleep(3)
    print(f"You have {chances} ❤️ chances to guess the number between 1 and 100!")
    time.sleep(3)

    print("\n🚦 The game begins in:")
    for i in range(5, 0, -1):
        print(f"   ⏳ {i}...")
        time.sleep(1)

    print("\n🔥 START 🔥\n")

    while chances > 0:
        print(f"Guesses left: {chances} ❤️")
        try:
            guess = int(input("👉 Enter your guess (1–100): "))
        except ValueError:
            print("⚠️ Oops! Please enter a valid number.\n")
            continue

        if not 1 <= guess <= 100:
            print("⚠️ Your guess must be between 1 and 100!\n")
            continue

        if guess == num:
            print("🎉🎊 BOOM! You guessed it right!!! 🏆👏")
            break
        else:
            print("❌ Wrong guess...")
            if guess > num:
                print(f"📉 The number is smaller than {guess}")
            else:
                print(f"📈 The number is bigger than {guess}")
        
        chances -= 1
        print("-" * 40 + "\n")

    if chances == 0:
        print("💀 Game Over! You’re out of chances 😢")
        print(f"🔎 The number was: {num}\n")

# Main loop
while True:
    play_game()
    again = input("🔁 Do you want to play again? (y/n): ").lower()
    if again != 'y':
        print("\n👋 Thanks for playing! See you next time 🎮✨\n")
        break
