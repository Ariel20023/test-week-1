import game_logic.game as game
import utils.deck as deck
if __name__ == "__main__":
    start = game.init_game()
    game.play_round(start["player_1"],start["player_2"])
    if start["player_1"]["won_pile"] > start["player_1"]["won_pile"] :
        print("p1 win")
    elif start["player_1"]["won_pile"] == start["player_1"]["won_pile"]:
        print("p2 win")
    else:
        print("draw")


