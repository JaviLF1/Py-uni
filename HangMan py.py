#We are going to do a hangman

secretWord="SILKSONG"
playingWord=[]
unrevealWord=["-" for x in range(len(secretWord))]
letterTrue=0
letterFalse=0
i=0

for letter in secretWord:
    playingWord.append(letter)

numOfGuess=5

def inputHangMan():

    

    for unknow in unrevealWord:
        print(unknow, end="  ")

    print("")

    print("Enter your guess, make shure it is just 1 letter")

    guess=str(input().upper())

    return guess[0]

def checkAttempt():

    global numOfGuess
    letterTrue=0
    i=0

    letterTry = inputHangMan()

    for elements in playingWord:
        if letterTry == elements:
            letterTrue +=1
            unrevealWord[i]=letterTry
        i +=1

    if letterTrue>0:
        print("The letter",letterTry," is right")
    else:
        numOfGuess = numOfGuess - 1
        print("The letter",letterTry," is wrong, you have",numOfGuess,"lives left")
    

    



while numOfGuess>0 and unrevealWord != playingWord:
    checkAttempt()

if numOfGuess==0:
    print("You have lost, best luck next time")
if unrevealWord==playingWord:
    print("Congratulations, you have won")


