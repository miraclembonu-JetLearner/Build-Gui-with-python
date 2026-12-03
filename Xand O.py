import random
from tkinter import *
from tkinter import messagebox
from functools import partial
from copy import deepcopy

sign = 0

#creates an empty board n
global board
board = [[" " for x in range(3)] for y in range(3)]     

def winner(imagine, win):
    return (
            (imagine[0][0] == win and imagine[0][1] == win and imagine[0][2] == win) or
            (imagine[1][0] == win and imagine[1][1] == win and imagine[1][2] == win) or
            (imagine[2][0] == win and imagine[2][1] == win and imagine[2][2] == win) or

            (imagine[0][0] == win and imagine[1][0] == win and imagine[2][0] == win) or
            (imagine[0][1] == win and imagine[1][1] == win and imagine[2][1] == win) or
            (imagine[0][2] == win and imagine[1][2] == win and imagine[2][2] == win) or

            (imagine[0][0] == win and imagine[1][1] == win and imagine[2][2] == win) or
            (imagine[0][2] == win and imagine[1][1] == win and imagine[2][0] == win)
    )

def get_text(i, j, gb, l1, l2):
    global sign
    if board[i][j] == " ":

        if sign % 2 == 0:
            l2.config(state=DISABLED)
            l1.config(state=ACTIVE)
            board[i][j] = "X"
        else:
            l1.config(state=DISABLED)
            l2.config(state=ACTIVE)
            board[i][j] = "O"
        sign += 1
        gb[i][j].config(text=board[i][j])
        if winner(board, "X"):
            gb.destroy()
            box = messagebox.showinfo("Tic-Tac-Toe", "Player X won the match")
        elif winner(board, "O"):
            gb.destroy()
            box = messagebox.showinfo("Tic-Tac-Toe", "Player O won the match")
        elif (isfull()):
            gb.destroy()
            box = messagebox.showinfo("Tic-Tac-Toe", "It is a Tie")

def isfree(i, j):
    return board[i][j] == " "

def isfull():
    flag = True
    for i in board:
        if(i.count(" ") > 0):
            flag = False
    return flag