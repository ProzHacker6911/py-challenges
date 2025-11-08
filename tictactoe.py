theboard = {"7":" ","8":" ","9":" ",
            "4":" ","5":" ","6":" ",
            "1":" ","2":" ","3":" "}
board_keys = []
for key in theboard:
    board_keys.append(key)
def printboard(board):
    print(board["7"]+"|"+board["8"]+"|"+board["9"])
    print("-+-+-+-")
    print(board["4"]+"|"+board["5"]+"|"+board["6"])
    print("-+-+-+-")
    print(board["1"]+"|"+board["2"]+"|"+board["3"])
def game():
    turn = "X"
    count = 0
    for i in range(10):
        printboard(theboard)
        print("It's your turn "+turn+" move to which place")
        move = input()
        if theboard[move] == " ":
            theboard[move] == turn
            count += 1
        else:
            print("This place is filled move to whichplace?")
            continue
        if count >= 5:
            #horizontal
            if theboard["7"] == theboard["8"] == theboard["9"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            elif theboard["4"] == theboard["5"] == theboard["6"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            elif theboard["1"] == theboard["2"] == theboard["3"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            #vertical
            elif theboard["9"] == theboard["6"] == theboard["3"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            elif theboard["8"] == theboard["5"] == theboard["2"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            elif theboard["7"] == theboard["4"] == theboard["1"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            #diagnal
            elif theboard["7"] == theboard["5"] == theboard["3"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
            elif theboard["9"] == theboard["5"] == theboard["1"] != " ":
                printboard(theboard)
                print("game over")
                print("****"+turn+"won****")
                break
        if count == 9:
            print("GAMEOVER")
            print("its a !!!TIE!!!")
        if turn == "X":
            turn = "O"
        else:
            turn = "X"
    restart = str(input("Do you want  to play again |Y|:|N| : "))
    if restart == "Y":
        for key in board_keys:
            theboard[key] = " "
        game()
if __name__ == "__main__":
    game()