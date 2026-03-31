cells = [' ',' ',' ',' ',' ',' ',' ',' ',' ']
def print_board():
    

    print(f'{cells[0]} | {cells[1]} | {cells[2]}')
    print('---------')
    print(f'{cells[3]} | {cells[4]} | {cells[5]}')
    print('---------')
    print(f'{cells[6]} | {cells[7]} | {cells[8]}')


def checkWin(current_player):
    
    
    # rows
    if (cells[0] == current_player and cells[1] == current_player and cells[2] == current_player):
        print(f'{current_player} player wins')
        return True
            
    elif(cells[3]  == current_player and  cells[4] == current_player and cells[5] == current_player):
        print(f'{current_player} player wins')
        return True
    elif (cells[6] == current_player and cells[7] == current_player and cells[8] == current_player):
        print(f'{current_player} player wins')
        return True   
        
    # diagonals
    elif (cells[0] == current_player and cells[4] == current_player and cells[8] == current_player ):
        print(f'{current_player} player wins')
        return True
    elif (cells[2] == current_player and cells[4] == current_player and cells[6] == current_player ):
        print(f'{current_player} player wins')
        return True        
        
    # columns 
    elif (cells[0] == current_player and cells[3] == current_player and cells[6] == current_player ):
        print(f'{current_player} player wins')
        return True       
    elif (cells[1] == current_player and cells[4] == current_player and cells[7] == current_player ):
        print(f'{current_player} player wins')
        return True    
    elif (cells[2] == current_player and cells[5] == current_player and cells[8] == current_player ):
        print(f'{current_player} player wins')
        return True
            


def checkDraw():
    if ' ' not in cells:
        print("Game is a draw")
        return True
        
        


# dont know how i am suppose to print it out?

print_board()

current_player = 'X'
turn = 0
player_input = None



while player_input != 'e':
    player_input = input('Enter cell (1-9) (press "e" to exit game): ')
    if player_input == 'e':
        break
    else:   
        player_input_int = int(player_input) - 1
        if(turn % 2 != 0):
            current_player = 'O'   
            cells[player_input_int] = current_player
        else:
            current_player = 'X'
            cells[player_input_int] = current_player
        
        print_board()
        
        if checkWin(current_player):
            break            
        elif checkDraw():
            break
        
        
        
        
        turn += 1
    
        
        
        
        









