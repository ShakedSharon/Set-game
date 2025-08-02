from board import Board

class Game:
    def __init__(self):
        self.playerScore = 0
        self.computerScore = 0
        self.board = Board()


    def removeAndOpen3Cards(self, indx1, indx2, indx3):
        self.board.remove3openCards(indx1, indx2, indx3)
        #If there is less then 12 open cards
        if self.board.getNumOfOpenCards() < 12:
            self.board.open3Cards()


    def gameOver(self):
        #End-game prints
        print(f"Player score: {self.playerScore}\nComputer score: {self.computerScore}")
        if self.playerScore > self.computerScore:
            print("The Player Won!!!")
        elif self.playerScore < self.computerScore:
            print("The Computer Won!!!")
        else:
            print("It's a draw!")
        print("Bye :)")


    #Validate list of 3 different numbers between 0-11
    def validInputList(self, inputLst):
        if len(inputLst) != 3:
            print("I don't understand, try again")
            return 0
        #validate only numbers between 0-open Cards number
        for x in inputLst:
            if not x.isdigit() or int(x) >= self.board.getNumOfOpenCards():
                print("I don't understand, try again")
                return 0
        #validate its list of 3 different numbers
        setOfinp = set(inputLst)
        if len(setOfinp) != 3:
            print("I don't understand, try again")
            return 0
        return 1


    #Requests input from the user and verifies that it is valid
    def getAndCheckInput(self):
        while True:
            inp = input("Choose 3 cards(indexes) that are a set: x y z. you can choose also: 'open 3 cards'|'quit' ")
            if inp == "quit":
                return 0
            if inp == "open 3 cards":
                #open 3 cards
                if self.board.open3Cards():
                    print("You chose to open 3 more cards")
                    print(self.board)
                else: #if no left new cards
                    print("There is no more cards")
                continue
            ##########################################
            if inp == "help":
                print(self.board.lookForSet())
                continue
            ##########################################
            inputLst = inp.split()
            #Validate list of 3 different numbers between 0-11
            if self.validInputList(inputLst) == 1:
                return inputLst
            #else - continue

    #Player turn
    def playerTurn(self):
        print(self.board)
        choiceArr = self.getAndCheckInput()
        if choiceArr == 0: #quit
            self.gameOver()
            return 0
        
        else: #the user chose a set
            #change the indxes from string to int, and found the cards
            choiceArr = [int(item) for item in choiceArr] 
            card1 = self.board.getCardByIndex(choiceArr[0])
            card2 = self.board.getCardByIndex(choiceArr[1])
            card3 = self.board.getCardByIndex(choiceArr[2])
            if self.board.are3CardsASet(card1, card2, card3):
                #If the cards he chose are a set
                print("Well done! The set: ", choiceArr)
                self.playerScore += 1
                self.removeAndOpen3Cards(choiceArr[0], choiceArr[1], choiceArr[2])
            else: #If the cards he chose are not a set
                print("Wrong!")
                if self.playerScore > 0:
                    self.playerScore -= 1
        return 1

    
    #Computer turn
    def computerTurn(self):
        print(self.board)
        computerSet = self.board.lookForSet()
        if len(computerSet) == 3: #If a set is found
            print("Well done! The set: ", computerSet)
            self.computerScore += 1
            self.removeAndOpen3Cards(computerSet[0], computerSet[1], computerSet[2])
        else: #No set found
            if self.board.open3Cards():
                print("Computer chose to open 3 more cards")
            else:
                print("There is no more cards or sets. GAME OVER")
                self.gameOver()
                return 0
        return 1


    def playSet(self):
        while 1:
            #Player's turn:
            if self.playerTurn():
                print(f"Player score: {self.playerScore}\nComputer score: {self.computerScore}")
            else:
                return 0
            #Computer's turn:
            if self.computerTurn():
                print(f"Player score: {self.playerScore}\nComputer score: {self.computerScore}")
            else:
                return 0
