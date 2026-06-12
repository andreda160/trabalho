import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import criar_board, faz_movimento, get_input_valido, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia, movimentoIA_facil, movimentoIA_medio

try:
    pygame.mixer.init()
    pygame.mixer.music.load('musica.mp3')
    pygame.mixer.music.play()
except Exception:
    pass

pygame.font.init()

NOMES_DIFICULDADE = {1: 'Facil', 2: 'Medio', 3: 'Dificil'}

def draw_board(win, board):
    height = 600
    width = 600
    tamanho = 600 / 3

    for i in range(1, 3):
        pygame.draw.line(win, (0, 0, 0), (0, i * tamanho), (width, i * tamanho), 3)
        pygame.draw.line(win, (0, 0, 0), (i * tamanho, 0), (i * tamanho, height), 3)

    font = pygame.font.SysFont('comicsans', 100)
    for i in range(0, 3):
        for j in range(0, 3):
            x = j * tamanho
            y = i * tamanho
            text = font.render(board[i][j], 1, (0, 0, 0))
            win.blit(text, (x + 75, y + 75))

def redraw_window(win, board, dificuldade):
    win.fill((200, 0, 0))
    draw_board(win, board)

    font_info = pygame.font.SysFont('comicsans', 22)
    label = font_info.render(f"Dificuldade: {NOMES_DIFICULDADE[dificuldade]}", 1, (255, 255, 255))
    win.blit(label, (5, 5))

def selecionar_dificuldade(win):
    font_titulo = pygame.font.SysFont('comicsans', 38)
    font_opcao = pygame.font.SysFont('comicsans', 30)

    while True:
        win.fill((200, 0, 0))

        titulo = font_titulo.render("Escolha a Dificuldade", 1, (0, 0, 0))
        op1 = font_opcao.render("1 - Facil (Aleatorio)", 1, (255, 255, 255))
        op2 = font_opcao.render("2 - Medio (Probabilistico)", 1, (255, 255, 255))
        op3 = font_opcao.render("3 - Dificil (Minimax)", 1, (255, 255, 255))

        win.blit(titulo, (300 - titulo.get_width() // 2, 150))
        win.blit(op1,   (300 - op1.get_width() // 2,   260))
        win.blit(op2,   (300 - op2.get_width() // 2,   310))
        win.blit(op3,   (300 - op3.get_width() // 2,   360))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1
                elif event.key == pygame.K_2:
                    return 2
                elif event.key == pygame.K_3:
                    return 3

def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")

    dificuldade = selecionar_dificuldade(win)
    if dificuldade is None:
        return

    board = criar_board()
    redraw_window(win, board, dificuldade)
    pygame.display.update()

    jogador = 0
    ganhador = verifica_ganhador(board)

    while not ganhador:
        i = None
        j = None
        print_board(board)

        if jogador == 0:
            jogou = False
            while not jogou:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()
                        i = int(pos[1] / 200)
                        j = int(pos[0] / 200)
                        jogou = True
        else:
            if dificuldade == 1:
                i, j = movimentoIA_facil(board, jogador)
            elif dificuldade == 2:
                i, j = movimentoIA_medio(board, jogador)
            else:
                i, j = movimento_ia(board, jogador)

        if verica_movimento(board, i, j):
            faz_movimento(board, i, j, jogador)
            jogador = (jogador + 1) % 2

        ganhador = verifica_ganhador(board)
        redraw_window(win, board, dificuldade)
        pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

main()
