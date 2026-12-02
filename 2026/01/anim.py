#!/usr/bin/env python3.10
import pygame
from time import sleep

pygame.init()
screen = pygame.display.set_mode((500, 450))

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)

RED = (255, 0, 0)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

def display_dict(d) :
    for i, (k, v) in enumerate(d.items()) :
        if len(d) <= 14 :
            text = my_font.render(f"Id : {k}, amount : {v}", False, GREEN if i < 3 else (RED if i >= len(d)-3 else WHITE))
            screen.blit(text, (10, 30*i + 20))
        else :
            text = my_font.render(" "*14 + "⋮", False, WHITE)
            screen.blit(text, (10, 233))
            if i < 7 :
                text = my_font.render(f"Id : {k}, amount : {v}", False, GREEN if i < 3 else WHITE)
                screen.blit(text, (10, 30*i + 20))
            elif i > len(d)-7 :
                text = my_font.render(f"Id : {k}, amount : {v}", False, RED if i >= len(d)-3 else WHITE)
                screen.blit(text, (10, 30*(i-len(d)+14) + 20))

def display_input(id) :
    text = my_font.render(f"Id : {id}", False, WHITE)
    screen.blit(text, (250, 20))

def display_res(d) :
    if len(d) > 3 :
        values = list(d.keys())
        text = my_font.render(f"Part 1 : {values[0]*values[1]*values[2]:,}".replace(",", " "), False, GREEN)
        screen.blit(text, (250, 218))
    
        text = my_font.render(f"Part 2 : {values[-1]*values[-2]*values[-3]:,}".replace(",", " "), False, RED)
        screen.blit(text, (250, 248))

def animate() :
    with open("input", encoding = "utf-8") as file :
        line_count = sum(1 for _ in file)
    with open("input", encoding = "utf-8") as file :
        occ = {}
        for i, lines in enumerate(file) :
            if i < 20 :
                sleep_time = 0.5-0.025*i
            elif i > line_count - 21 :
                sleep_time = 0.025*(21 + i - line_count)
            else :
                sleep_time = 0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN :
                    if event.key == pygame.K_ESCAPE :
                        return False
            screen.fill((0,0,0))
            id = int(lines.split()[0])
            if id in occ.keys() :
                occ[id] += 1
            else :
                occ[id] = 1
            sorted_occ = dict(sorted(occ.items(), key=lambda item: item[1], reverse = True))
            display_dict(sorted_occ)
            display_res(sorted_occ)
            display_input(id)
            pygame.display.update()
            sleep(sleep_time)
    return True

run = True

while run :
    run = animate()
    if run :
        sleep(5)

pygame.quit()
