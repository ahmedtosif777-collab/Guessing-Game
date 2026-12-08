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