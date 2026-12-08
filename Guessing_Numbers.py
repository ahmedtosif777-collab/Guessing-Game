#BY CODE WITH HARRY
# import random
# n = random.randint(1,80)
# a = -1
# Gueses = 1
# while (a!=n):
#     a = int(input("Guess the number between 1 and 80: "))
#     if (a>n):
#         print("Lower number please!")
#         Gueses +=1
#     elif (a<n):
#         print("Higher number please!")
#         Gueses +=1

# print(f"You have Guessed the number {n} correctly in {Gueses} attempt")

#CLASS METHOD BY CHATGPT
import random
class Newgame():

    def __init__(self):
        self.number = random.randint(1,50)
        self.guesses = 1
    def play(self):
            while True:
                 guess = int(input("Guess the number between (1-50)"))
                 self.guesses +=1
                 if guess>self.number:
                      print("Lower number please!")
                 elif  guess<self.number:
                    print("Higher number please!")
                 else:
                    print(f"You have Guessed the number {self.number} correctly in {self.guesses} attempts")
                    break
game = Newgame()
game.play()