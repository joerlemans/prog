import doctest

Board = list[list[int]]

def is_won(board: Board) -> bool:
    """
    Controleert of het bord in een winnende configuratie staat. Geeft True als
    de configuratie winnend is, False als dat niet het geval is.

    >>> b_win = [[0, 1, 2, 3], [4, 5, 6, 7], 
    ...          [8, 9, 10, 11], [12, 13, 14, 15]]
    >>> is_won(b_win)
    True
    >>> b_loss = [[15, 14, 13, 12], [11, 10, 9, 8], 
    ...           [7, 6, 5, 4], [3, 1, 2, 0]]
    >>> is_won(b_loss)
    False
    >>> b_almost = [[1, 0, 2, 3], [4, 5, 6, 7], 
    ...             [8, 9, 10, 11], [12, 13, 14, 15]]
    >>> is_won(b_almost)
    False
    """
    win = False
    if board == [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14 ,15]]:
        win = True
    return win

def move_tile(board: Board, tile: int) -> bool:
    """
    Als de te verplaatsen tegel verplaatsbaar is: schuift de tegel in de
    configuratie van het bord en geeft True. Als dat niet het geval is, blijft
    het bord in de oorspronkelijke configuratie en functie geeft False.

    >>> b = [[1, 0, 2, 3], [4, 5, 6, 7], 
    ...      [8, 9, 10, 11], [12, 13, 14, 15]]
    >>> move_tile(b, 1)
    True
    >>> b == [[0, 1, 2, 3], [4, 5, 6, 7], 
    ...       [8, 9, 10, 11], [12, 13, 14, 15]]
    True
    >>> move_tile(b, 15)
    False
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

    >>> b = [[0, 1, 2, 3], [4, 5, 6, 7], 
    ...      [8, 9, 10, 11], [12, 13, 14, 15]]
    >>> print_board(b)
     0  1  2  3 
     4  5  6  7 
     8  9 10 11 
    12 13 14 15 
    >>> b2 = [[1, 2, 3, 4], [5, 6, 7, 8], 
    ...       [9, 10, 11, 12], [13, 14, 15, 0]]
    >>> print_board(b2)
     1  2  3  4 
     5  6  7  8 
     9 10 11 12 
    13 14 15  0 
    >>> b3 = [[15, 14, 13, 12], [11, 10, 9, 8], 
    ...       [7, 6, 5, 4], [3, 1, 2, 0]]
    >>> print_board(b3)
    15 14 13 12 
    11 10  9  8 
     7  6  5  4 
     3  1  2  0 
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

    >>> b = create_board()
    >>> len(b)
    4
    >>> b[0][0]
    15
    >>> b[3][3]
    0
    """
    return [[15, 14, 13, 12], [11, 10, 9, 8], [7, 6, 5, 4], [3, 1, 2, 0]]

if __name__ == '__main__':
    doctest.testmod()
    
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