def division_card(package_card):
    card=[]
    for i in range(1,6):
        index_card = [i],package_card.pop()
        card.append(index_card)
    return card