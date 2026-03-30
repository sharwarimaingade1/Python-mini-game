def get_guess():
    return int(input("Guess the number(1-10): "))
   
def check_guess(secret,guess):
    if guess < 1 or guess > 10:
     return "Invalid"
    elif guess > secret:
       return "High"
    elif guess < secret:
        return "Low"
    else:
        return "Correct"
    
import random

def play_game():
   secret = random.randint(1 ,10)
   attempt = 1
   max_attempt=3
   guess=get_guess()

   while guess != secret and attempt < max_attempt:
      result = check_guess(secret, guess)

      if result == "Invalid":
         print("Enter number between 1-10")
      elif result == "High":
         print("Too High")
      elif result == "Low":
         print("Too Low")
        
      attempt += 1
      guess=get_guess()
      
      
   if guess == secret:
         print(f"Correct, You guessed it in {attempt} tries ")
   else:
         print(f" Game over !😥 , Number was {secret}")

play_game()
          