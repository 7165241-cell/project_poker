import random
def cards():
    Shapes = ["♧", "♢", "♥","♤"]
    package_card =[]
    for i in Shapes:
        for num in range(2,15):
            card = (num,i)
            package_card.append(card)
            random.shuffle(package_card)
    return package_card

    

    

    

