
def create_player(name = "AI") -> dict:
    player = {"name":name,"hand":[],"won_pile":[]}
    return player

def init_game()->dict :
    # import utils.deck
    player_1 = create_player("ariel")
    player_2 = create_player()
    package = create_deck()
    Mixed_pack = shuffle(package)
    for i in range(26):
        player_1["hand"].append(Mixed_pack[i])
    for y in range(26,52):
        player_2["hand"].append(Mixed_pack[y])
    package_status = {"deck":Mixed_pack,"player_1":player_1,"player_2": player_2}
    return package_status



def play_round(p1:dict,p2:dict):
    card_of_p1 = p1["hand"][0]
    card_of_p2 = p2["hand"][0]
    who_won = compare_cards(card_of_p1,card_of_p2)
    if who_won == "p1":
        p1["won_pile"].append( card_of_p1)
        p1["won_pile"].append(card_of_p2)
        p1["hand"].remove( card_of_p1)
        p2["hand"].remove( card_of_p2)
    if  who_won == "p2":
        p2["won_pile"].append(card_of_p1)
        p2["won_pile"].append(card_of_p2)
        p1["hand"].remove(card_of_p1)
        p2["hand"].remove( card_of_p2)











