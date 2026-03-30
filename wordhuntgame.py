import random

word=['python', 'css','linux','html','c++','java']

secret_word=random.choice(word)

print("🎮 Welcome to Word Hunt")
print(f"Hint 👉 First letter {secret_word[0]}")
print(f"Hint 👉 Length: {len(secret_word)} letters")

attempt = 1
max_attempt = 3

guess=input("Guess the word: ").lower()

while guess != secret_word and attempt < max_attempt:
    print("Wrong guess 😥, Try again! ")

    attempt += 1
    guess=input("Guess again: ").lower()

if guess == secret_word:
    print(f"🎉 correct!, You guessed it in {attempt} tries")
else:
    print(f"😥 Game over! The Word Was {secret_word} ")