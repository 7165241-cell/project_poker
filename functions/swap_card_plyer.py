def swap_card(package_card,plyer_card):
    print(plyer_card)
    replace = input("You can exchange up to three cards. Would you like to exchange anything y/n : ")
    if replace == "n":
        return plyer_card
    elif replace == "y":
        try:
            index_car = input("enter a index is number 1-5 : ").split()
            index_plyer = []
            for i in index_car:
                index_plyer.append(int(i))
            if len(index_plyer) > 3:
                print("number len ia index big in trry")
            else:
                for index in index_plyer:
                    if index > 0 and index <= 5:
                        plyer_card[index-1]=package_card.pop()
                        print(plyer_card)
            print(plyer_card)
            return plyer_card
        except ValueError:
            print("Please enter the card number : ")
            


