# generate random account from the game
from day14_data import data
import random

print("welcome to the higher lower game.")

def check_answer(user_answer,followersA, followersB ):
  if followersA >followersB :
    return user_answer =="a"
  else:
    return user_answer == "b"

score = 0
game_should_continue = True

while game_should_continue:
# generate  the account data into printable formate
  player_A = random.choice(data)
  player_B = random.choice(data)
  if player_A == player_B:
    player_B = random.choice(data)

  print("compare A:- " + player_A["name"] + ", " + player_A["description"] + ", from " + player_A["country"])
  print("Vs")
  print("Against B:- " + player_B["name"] + ", a " + player_B["description"] + ", from " + player_B["country"])

# ask user for a guess
  user_answer = input("Who has more followers? Type 'A' or 'B': ").lower()

# check if user is correct.
# get follower count
  followersA = player_A['follower_count']
  followersB = player_B['follower_count']
  print(player_A['follower_count'])
  print(player_B['follower_count'])
  is_correct = check_answer(user_answer, followersA, followersB)
# give user feedback on their guess.
# score keeping.

  if is_correct:
    score+=1
    print(f"you're right! current score: {score}")
  else:
    game_should_continue=False
    print(f"Sorry, that's wrong! final score: {score} ")

