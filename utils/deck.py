def create_card(rank:str,suite:str) -> dict:
    card = {}
    if rank == "A":
        card = {"rank":rank,"suite":suite, "value":14}
    elif  rank == "K":
        card = {"rank":rank,"suite":suite, "value":13}
    elif rank == "Q":
        card = {"rank":rank,"suite":suite, "value":12}
    elif rank =="J":
        card = {"rank":rank,"suite":suite, "value":11}
    else:
        card = {"rank":rank,"suite":suite, "value":int(rank)}
    return card

def compare_cards(p1_card:dict, p2_card:dict) -> str :
    if p1_card["value"] > p2_card["value"]:
        return "p1"
    elif p1_card["value"] < p2_card["value"]:
        return "p2"
    else:
        return 'WAR'



def create_deck() -> list[dict] :
    Pack_of_cards = [
        {"rank": "2", "suite": "h", "value": 2},
        {"rank": "2", "suite": "c", "value": 2},
        {"rank": "2", "suite": "d", "value": 2},
        {"rank": "2", "suite": "s", "value": 2},
        {"rank": "3", "suite": "h", "value": 3},
        {"rank": "3", "suite": "c", "value": 3},
        {"rank": "3", "suite": "d", "value": 3},
        {"rank": "3", "suite": "s", "value": 3},
        {"rank": "4", "suite": "h", "value": 4},
        {"rank": "4", "suite": "c", "value": 4},
        {"rank": "4", "suite": "d", "value": 4},
        {"rank": "4", "suite": "s", "value": 4},
        {"rank": "5", "suite": "h", "value": 5},
        {"rank": "5", "suite": "c", "value": 5},
        {"rank": "5", "suite": "d", "value": 5},
        {"rank": "5", "suite": "s", "value": 5},
        {"rank": "6", "suite": "h", "value": 6},
        {"rank": "6", "suite": "c", "value": 6},
        {"rank": "6", "suite": "d", "value": 6},
        {"rank": "6", "suite": "s", "value": 6},
        {"rank": "7", "suite": "h", "value": 7},
        {"rank": "7", "suite": "c", "value": 7},
        {"rank": "7", "suite": "d", "value": 7},
        {"rank": "7", "suite": "s", "value": 7},
        {"rank": "8", "suite": "h", "value": 8},
        {"rank": "8", "suite": "c", "value": 8},
        {"rank": "8", "suite": "d", "value": 8},
        {"rank": "8", "suite": "s", "value": 8},
        {"rank": "9", "suite": "h", "value": 9},
        {"rank": "9", "suite": "c", "value": 9},
        {"rank": "9", "suite": "d", "value": 9},
        {"rank": "9", "suite": "s", "value": 9},
        {"rank": "10", "suite": "h", "value": 10},
        {"rank": "10", "suite": "c", "value": 10},
        {"rank": "10", "suite": "d", "value": 10},
        {"rank": "10", "suite": "s", "value": 10},
        {"rank": "J", "suite": "h", "value": 11},
        {"rank": "J", "suite": "c", "value": 11},
        {"rank": "J", "suite": "d", "value": 11},
        {"rank": "J", "suite": "s", "value": 11},
        {"rank": "Q", "suite": "h", "value": 12},
        {"rank": "Q", "suite": "c", "value": 12},
        {"rank": "Q", "suite": "d", "value": 12},
        {"rank": "Q", "suite": "s", "value": 12},
        {"rank": "K", "suite": "h", "value": 13},
        {"rank": "K", "suite": "c", "value": 13},
        {"rank": "K", "suite": "d", "value": 13},
        {"rank": "K", "suite": "s", "value": 13},
        {"rank": "A", "suite": "h", "value": 14},
        {"rank": "A", "suite": "c", "value": 14},
        {"rank": "A", "suite": "d", "value": 14},
        {"rank": "A", "suite": "s", "value": 14}
    ]
    return Pack_of_cards



def shuffle(Pack:list[dict]) -> list[dict] :
    import random

    for i in range(1000):
        index_1 = random.randint(0, 51)
        index_2 = random.randint(0, 51)
        if index_1 == index_2:
            continue
        else:
            Pack[index_1],Pack[index_2] = Pack[index_2],Pack[index_1]
    return Pack
























