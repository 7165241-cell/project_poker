from data.new_cards import cards#כול הקלפים
from functions.one_card import deal_one_card #מחזיר כרטיס אחד
from functions.dealing_cards import division_card #רשימה של חמש כרטיסים
from functions.swap_card_plyer import swap_card

def pleyer_game():
    plyer_card = []
    computer_card = []
    package_card = cards()#כול הרשימה
    card_one = deal_one_card(package_card)#מחזיר קלף אחד
    plyer_card = division_card(package_card)#מחזיר רשימה של חמש כלפים
    computer_card = division_card(package_card)#מחזיר רשימה של חמש כלפים
    swap_card(package_card,plyer_card)
    


