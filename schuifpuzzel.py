Board = list[list[int]]

def is_won(board: Board) -> bool:
    """
    Controleert of het bord in een winnende configuratie staat. Geeft True als
    de configuratie winnend is, False als dat niet het geval is.
    """
    win = False
    if board == [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14 ,15]]:
        win = True
    return win

def move_tile(board: Board, tile: int) -> bool:
    """
    Als de te verplaatsten tegel verplaatsbaar is: schuift de tegel in de
    configuratie van het bord en geeft True. Als dat niet het geval is, blijft
    het bord in de oorspronkelijke configuratie en functie geeft False.
    """
    for i in range(4):
        for j in range(4):
            if board[i][j] == tile:
                p, q = i, j
                break
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                s, t = i, j
                break
    valid = False
    if p == s and abs(q - t) == 1:
        board[p][q], board[s][t] = board[s][t], board[p][q]
        valid = True
    if q == t and abs(p - s) == 1:
        board[p][q], board[s][t] = board[s][t], board[p][q]
        valid = True
    return valid
        

def print_board(board: Board) -> None:
    """
    Print alle rijen van het bord onder elkaar. Het format is zoals in de
    voorbeelden onderaan de opdracht.
    """
    for i in range(4):
        for j in range(4):
            print(f"{board[i][j]:2} ", end="")
        print()

def create_board() -> Board:
    """
    Initialiseert een bord van formaat 4 x 4.
    Sorteert de nummers op aflopende volgorde van links boven naar rechts beneden.
    De volgorde van de tegels 1 en 2 is verwisseld.
    """
    return [[15, 14, 13, 12], [11, 10, 9, 8], [7, 6, 5, 4], [3, 1, 2, 0]]

if __name__ == '__main__':
    print("Welkom bij de schuifpuzzel!")
    board = create_board()
    print(board)
    while not is_won(board):
        print_board(board)
        tile = input("Tegel die je wil schuiven: ")
        valid = move_tile(board, int(tile))
        if not valid:
            print("Deze tegel kan je niet schuiven.")
    print("Gefeliciteerd, je hebt de schuifpuzzel opgelost!")