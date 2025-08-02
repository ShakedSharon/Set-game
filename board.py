from card import Card

import random
shapes = ["rhombus", "wave", "ellipse"]
colores = ["red", "green", "purple"]
fillings = ["empty", "striped", "solid"] 

class Board:
    def __init__(self):
        cards = []  #create the 81 play cards
        for n in range(1,4):
            for shape in shapes:
                for color in colores:
                    for filling in fillings:
                        cards.append(Card(n,shape,color,filling))
        random.shuffle(cards)
        self.cards = cards[12:] #without 12 opend first cards
        self.openCards = cards[:12] #the first 12 opend cards
        
    #Board as a string
    def __str__(self):
        s=''
        k = 0
        for i in range(3):
            for j in range(len(self.openCards)//3):
                s += str(self.openCards[k]) + "\t"
                k+=1
            s+= '\n'
        return s


    #Remove 3 open cards from the board
    def remove3openCards(self, indx1, indx2, indx3):
        indxArr = [indx1, indx2, indx3]
        indxArr.sort() #small to big. pop will bring out the biggest
        self.openCards.pop(indxArr.pop())
        self.openCards.pop(indxArr.pop())
        self.openCards.pop(indxArr.pop())


    #Completes the missing cards on the board (to 12)
    def open3Cards(self):
        #Check there are enough cards on the list
        if len(self.cards) < 3:
            return 0
        #Move 3 cards from cards to openCards
        for i in range(3):
            self.openCards.append(self.cards.pop())
        return 1


    #Checks if 3 given cards are a set
    def are3CardsASet(self, card1, card2, card3):       
        #Checks if all 3 properties are the same or different. using set
        if len({card1.num, card2.num, card3.num}) != 2: #or len({card1.num, card2.num, card3.num}) == 3:
            if len({card1.shape, card2.shape, card3.shape}) != 2: #or len({card1.shape, card2.shape, card3.shape}) == 3:
                if len({card1.color, card2.color, card3.color}) != 2: #or len({card1.color, card2.color, card3.color}) == 3:
                    if len({card1.filling, card2.filling, card3.filling})!= 2: #or len({card1.filling, card2.filling, card3.filling}) == 3:
                        return True
        return False


    #Return the open card in the given index
    def getCardByIndex(self, indx):
        return self.openCards[indx]

    #Return the numbers of the open cards on the board
    def getNumOfOpenCards(self):
        return len(self.openCards)


    #Looking for a set in the open cards
    def lookForSet(self):
        #Check any possible combination of 3 cards from the open cards
        for i in range(len(self.openCards)-2):
            for j in range(i+1, len(self.openCards)-1):
                for k in range(j+1, len(self.openCards)):
                    if self.are3CardsASet(self.openCards[i], self.openCards[j], self.openCards[k]):
                        return [i, j, k]
        #If there is no set
        return [-1]
