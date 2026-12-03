#!/usr/bin/env python3.10
import pygame
from time import sleep

pygame.init()
screen = pygame.display.set_mode((7*140 + 210, 7 * 140 + 20))

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)
clock = pygame.time.Clock()


GREEN = (0, 255, 0)
WHITE = (0, 0, 0) # Yes, it's black

def display(p1, p2, field, i, j, ki, kj) :
    screen.fill((0, 0, 0))
    for i_ in range(len(field)) :
        for j_ in range(len(field)) :
            if field[i_][j_] == "#" :
                pygame.draw.rect(screen, GREEN, (30 + j_*7, 10 + i_*7 , 6, 6))
            else :
                pygame.draw.rect(screen, WHITE, (30 + j_*7, 10 + i_*7 , 6, 6))

    if kj > 0 :
        coord = ((i, j), (i+ki, j+kj), (i+ki+kj, j-ki+kj), (i+kj, j-ki))
        if all(field[c[0]][c[1]] == "#" for c in coord) :
            p2 += 1
            if not ki :
                p1 += 1
            pygame.draw.polygon(screen, (0, 0, 255), [(30+c[1]*7 + 3.5, 10+c[0]*7 + 3.5) for c in coord], 2)
        else :
            pygame.draw.polygon(screen, (255, 0, 0), [(30+c[1]*7 + 3.5, 10+c[0]*7 + 3.5) for c in coord], 2)

    text = my_font.render(f"Part 1: {p1}", False, (255, 255, 255))
    screen.blit(text, (1040, screen.get_height()/2 - 35))

    text = my_font.render(f"Part 2: {p2}", False, (255, 255, 255))
    screen.blit(text, (1040, screen.get_height()/2 + 35))
    pygame.display.update()
    return p1, p2

def animate2() :
    nb_p1 = 0
    nb_p2 = 0
    field = []
    trees = {}
    with open("input") as f :
        for i, line in enumerate(f) :
            field.append(line)
            trees[i] = []
            for j in range(len(line)) :
                if line[j] == "#" :
                    trees[i].append(j)
    display(nb_p1, nb_p2, field, 0, 0, 0, 0)
    for i in range(len(field)) :
        for j in trees[i] :
            for ki in range(min(len(field)-i, j+1)) :
                for kkj in trees[i + ki] :
                    kj = kkj - j
                    if max(1, ki-j) <= kj < min(len(field[0])-j, len(field) - i - ki) :
                        nb_p1, nb_p2 = display(nb_p1, nb_p2, field, i, j, ki, kj)
    print(nb_p1, nb_p2)
    return True

run = True

while run :
    run = animate2()
    if run :
        sleep(3)

pygame.quit()
