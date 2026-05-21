from tkinter import *
import random
import copy

# GUI Variables

root = Tk()
root.title("XO Game")
root.geometry("700x800")
root.configure(bg="#d3d3d3")

player1_name = StringVar()
player2_name = StringVar()
game_mode = StringVar()

# ========= GLOBAL VARIABLES =========
current_player = "X"
scores = {"X": 0, "O": 0}
buttons = []
spots = {i: str(i) for i in range(1, 10)}
player1 = ""
player2 = ""
player1_symbol = "x"
player2_symbol = "o"
starting_player = "X"



# ========= UI HANDLERS =========

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

def show_start_screen():
    clear_screen()
    Label(root, text="XO Game", font=("Segoe Print", 48 , "bold"), fg="white", bg="#001f3f").pack(pady=40)
    Button(root, text="Start Game", font=("Helvetica", 20, "bold"),
            bg="#001f3f", fg="white", padx=30, pady=15, relief="raised", borderwidth=3,
            command=show_mode_selection).pack(pady=20)
    
def show_mode_selection():
    clear_screen()
    Label(root, text="XO Game", font=("Segoe Print", 42, "bold"), fg="white", bg="#001f3f").pack(pady=30)
    Button(root, text="Play vs Computer", font=("Helvetica", 16), bg="#001f3f", fg="white",
            width=20, relief="raised", borderwidth=3, command=show_difficulty_selection).pack(pady=10)
    Button(root, text="2 Players", font=("Helvetica", 16), bg="#001f3f", fg="white",
            width=20, relief="raised", borderwidth=3, command=lambda: show_name_entry_screen("2players")).pack(pady=10)
    Button(root, text="Exit Game", font=("Helvetica", 16), bg="#8B0000", fg="white",
            width=20, relief="raised", borderwidth=3, command=root.destroy).pack(pady=10)

def show_difficulty_selection():
    clear_screen()
    Label(root, text="Select Difficulty", font=("Verdana", 16), bg="#d3d3d3", fg="#001f3f").pack(pady=30)
    Button(root, text="Easy", font=("Helvetica", 16), bg="#001f3f", fg="white",
            width=20, relief="raised", borderwidth=3, command=lambda: show_name_entry_screen("computer_easy")).pack(pady=10)
    Button(root, text="Hard", font=("Helvetica", 16), bg="#001f3f", fg="white",
            width=20, relief="raised", borderwidth=3, command=lambda: show_name_entry_screen("computer_hard")).pack(pady=10)
    Button(root, text="Back", font=("Helvetica", 16), bg="#8B0000", fg="white",
            width=20, relief="raised", borderwidth=3, command=show_mode_selection).pack(pady=10)

def show_name_entry_screen(mode):
    clear_screen()
    game_mode.set(mode)
    Label(root, text="Enter Player Name(s)", font=("Verdana", 16), bg="#d3d3d3", fg="#001f3f").pack(pady=20)

    player1_entry = Entry(root, textvariable=player1_name, font=("Verdana", 16), width=25, fg='grey', justify="center")
    player1_entry.insert(0, "Enter your name (X)")
    player1_entry.bind("<FocusIn>", lambda e: clear_placeholder(player1_entry, "Enter your name (X)"))
    player1_entry.bind("<FocusOut>", lambda e: restore_placeholder(player1_entry, "Enter your name (X)"))
    player1_entry.bind("<Return>", lambda e: submit_names())  # إرفاق زر Enter بالوظيفة submit_names
    player1_entry.pack(pady=10)

    if mode == "2players":
        player2_entry = Entry(root, textvariable=player2_name, font=("Verdana", 16), width=25, fg='grey', justify="center")
        player2_entry.insert(0, "Enter second name (O)")
        player2_entry.bind("<FocusIn>", lambda e: clear_placeholder(player2_entry, "Enter second name (O)"))
        player2_entry.bind("<FocusOut>", lambda e: restore_placeholder(player2_entry, "Enter second name (O)"))
        player2_entry.bind("<Return>", lambda e: submit_names())  # إرفاق زر Enter بالوظيفة submit_names
        player2_entry.pack(pady=10)

    Button(root, text="Enter", font=("Helvetica", 16, "bold"), bg="#001f3f", fg="white", padx=20, pady=10,
            relief="raised", borderwidth=3, command=submit_names).pack(pady=15)
    Button(root, text="Back", font=("Helvetica", 16), bg="#8B0000", fg="white", width=20,
            relief="raised", borderwidth=3, command=show_mode_selection).pack(pady=10)
def clear_placeholder(entry, placeholder):
    if entry.get() == placeholder:
        entry.delete(0, "end")
        entry.config(fg='black')

def restore_placeholder(entry, placeholder):
    if entry.get() == "":
        entry.insert(0, placeholder)
        entry.config(fg='grey')

def show_error(message):
    error_frame = Frame(root, bg="#ffe6e6", padx=10, pady=5, highlightbackground="red", highlightthickness=1)
    error_frame.pack(pady=5)
    Label(error_frame, text=message, font=("Verdana", 11), fg="red", bg="#ffe6e6").pack()
    root.after(3000, error_frame.destroy)

def submit_names():
    global player1, player2
    p1 = player1_name.get().strip()
    p2 = player2_name.get().strip() if game_mode.get() == "2players" else "Computer"

    if not p1 or p1 == "Enter your name (X)":
        show_error("Please enter Player 1's name.")
        return


    if game_mode.get() == "2players" and (not p2 or p2 == "Enter second name (O)"):
        show_error("Please enter Player 2's name.")
        return

    player1 = p1
    player2 = p2
    reset_game()

def show_game_screen():
    clear_screen()
    global buttons, spots, current_player
    spots = {i: str(i) for i in range(1, 10)}
    current_player = "X"

    header = Frame(root, bg="#E3F6F5")
    header.pack(pady=10)

    Label(header, text=f"{player1} (X): {scores['X']}", font=("Helvetica", 12, "bold"),
            fg="#001f3f", bg="#E3F6F5").grid(row=0, column=0, padx=30)
    Label(header, text=f"{player2} (O): {scores['O']}", font=("Helvetica", 12, "bold"),
            fg="#001f3f", bg="#E3F6F5").grid(row=0, column=1, padx=30)

    
    board_frame = Frame(root, bg="#E3F6F5")
    board_frame.pack(pady=30)

    buttons = []
    for i in range(3):
        row = []
        for j in range(3):
            btn = Button(board_frame, text="", font=("Helvetica", 20), width=5, height=2,
                        bg="#001f3f", fg="white", command=lambda r=i, c=j: on_cell_click(r, c))
            btn.grid(row=i, column=j, padx=5, pady=5)
            row.append(btn)
        buttons.append(row)

    Button(root, text="Restart", font=("Helvetica", 12), bg="yellow", fg="black", width=20,
            relief="raised", borderwidth=3, command=lambda: reset_game()).pack(pady=20)  
    Button(root, text="New Game", font=("Helvetica", 12), bg="#343a40", fg="white", width=20,
            relief="raised", borderwidth=3, command=lambda: full_restart() ).pack(pady=10)  
    
def on_cell_click(row, col):
    global current_player
    idx = row * 3 + col + 1

    if buttons[row][col]["text"] == "":
        if current_player == "X":
            buttons[row][col].config(text="X")
            spots[idx] = "x"
        elif current_player == "O":
            buttons[row][col].config(text="O")
            spots[idx] = "o"
        else:
            return  # في حالة خطأ

        winner = check_winner(spots)
        if winner:
            update_score(current_player)
            winning_combos = [[1,2,3],[4,5,6],[7,8,9],
                            [1,4,7],[2,5,8],[3,6,9],
                            [1,5,9],[3,5,7]]
            for combo in winning_combos:
                if all(spots[i] == spots[combo[0]] for i in combo):
                    for idx in combo:
                        row = (idx - 1) // 3
                        col = (idx - 1) % 3
                        buttons[row][col].config(bg="#28a745")
                    break
            show_winner_message(current_player)
            return
        elif all(spots[i] in ['x', 'o'] for i in range(1, 10)):
            show_draw_message()
            return

        # تبديل الدور
        if game_mode.get() in ["computer_easy", "computer_hard"] and current_player == "X":
            current_player = "O"
            if game_mode.get() == "computer_easy":
                computer_easy_move()
            else:
                computer_hard_move()
        else:
            current_player = "O" if current_player == "X" else "X"
def computer_easy_move():
    global current_player
    available = [i for i in range(1, 10) if spots[i] not in ['x', 'o']]
    if available:
        move = random.choice(available)
        update_button(move, "O", "o")
        winner = check_winner(spots)
        if winner:
            update_score("O")
            show_winner_message("O")
        elif all(spots[i] in ['x', 'o'] for i in range(1, 10)):
            show_draw_message()
        else:
            current_player = "X"
def disable_buttons():
    for row in buttons:
        for button in row:
            button.config(state="disabled")
def computer_hard_move():
    global current_player
    move = final_move()
    update_button(move, "O", "o")
    winner = check_winner(spots)
    if winner:
        update_score("O")
        show_winner_message("O")
    elif all(spots[i] in ['x', 'o'] for i in range(1, 10)):
        show_draw_message()
    else:
        current_player = "X"

def update_button(index, symbol_gui, symbol_logic):
    row = (index - 1) // 3
    col = (index - 1) % 3
    buttons[row][col].config(text=symbol_gui)
    spots[index] = symbol_logic

def final_move():
    best_score = -float('inf')
    move = -1
    for i in range(1, 10):
        if spots[i] not in ['x', 'o']:
            test_board = spots.copy()
            test_board[i] = "o"
            score = minmax(test_board, 0, False)
            if score > best_score:
                best_score = score
                move = i
    return move

def minmax(board, depth, is_minimizing):
    winner = check_winner(board)
    if winner == "o":
        return 10 - depth
    elif winner == "x":
        return depth - 10
    elif all(board[i] in ['x', 'o'] for i in range(1, 10)):
        return 0

    if is_minimizing:
        best = -float('inf')
        for i in range(1, 10):
            if board[i] not in ['x', 'o']:
                test_board = board.copy()
                test_board[i] = "o"
                score = minmax(test_board, depth + 1, False)
                best = max(score, best)
        return best
    else:
        best = float('inf')
        for i in range(1, 10):
            if board[i] not in ['x', 'o']:
                test_board = board.copy()
                test_board[i] = "x"
                score = minmax(test_board, depth + 1, True)
                best = min(score, best)
        return best

def check_winner(board):
    winning = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[3,5,7]]
    for cond in winning:
        if board[cond[0]] == board[cond[1]] == board[cond[2]]:
            return board[cond[0]]
    return None

def update_score(player):
    scores[player] += 1

def show_winner_message(player):
    disable_buttons()
    Label(root, text=f"Player {player} wins!", font=("Verdana", 16), fg="#001f3f", bg="#E3F6F5").pack(pady=20)
    Button(root, text="Next", font=("Helvetica", 12), bg="#001f3f", fg="white", width=20,
            relief="raised", borderwidth=3, command=reset_game_1).pack(pady=10)
    Button(root, text="Exit", font=("Helvetica", 12), bg="#8B0000", fg="white", width=20,
            relief="raised", borderwidth=3, command=root.quit).pack(pady=10)

def show_draw_message():
    disable_buttons()
    Label(root, text="It's a Draw!", font=("Verdana", 16), fg="#001f3f", bg="#E3F6F5").pack(pady=20)
    Button(root, text="Next", font=("Helvetica", 12), bg="#001f3f", fg="white", width=20,
            relief="raised", borderwidth=3, command=reset_game_1).pack(pady=10)

def reset_game():
    global current_player
    current_player = "X"
    show_game_screen()
def reset_game_1():
    global current_player
    global starting_player
    current_player = starting_player
    if starting_player == "X":
        starting_player = "O"
    else:
        starting_player ="X"
    show_game_screen()

def full_restart():
    global scores, player1_name, player2_name, player1, player2
    scores = {"X": 0, "O": 0}
    player1_name.set("")
    player2_name.set("")
    player1 = ""
    player2 = ""
    reset_game()
    show_mode_selection()

# Start the GUI
show_start_screen()
root.mainloop()