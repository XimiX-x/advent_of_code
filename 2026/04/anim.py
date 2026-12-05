#!/usr/bin/env python3.10
import pygame
from time import sleep

pygame.init()
screen = pygame.display.set_mode((400, 250))
clock = pygame.time.Clock()

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)

RED     = (255, 0, 0)
ORANGE  = (255, 165, 0)
YELLOW  = (255, 255, 0)
GREEN   = (0, 255, 0)
BLUE    = (0, 0, 255)
VIOLET  = (255, 0, 255)
col = {"r" : RED, "o" : ORANGE, "y" : YELLOW, "g" : GREEN, "b" : BLUE, "v" : VIOLET}
WHITE = (255, 255, 255)

def compute_seq(barcode) :
    col_index = {col : [] for col in ("r", "o", "y", "g", "b", "v")}
    for i, elem in enumerate(barcode) :
        if elem != "?" :
            col_index[elem].append(i)
    letters = [k for k in col_index.keys() if col_index[k]]
    size_pattern = len(letters)
    if size_pattern <= 1 :
        return letters[0] if size_pattern == 1 else "?"
    failed = True
    seq = ["?" for _ in range(size_pattern)]
    while failed and size_pattern < len(barcode) :
        failed = False
        for key in letters :
            for index in col_index[key] :
                new_pos = index % size_pattern
                new = seq[new_pos] == "?"
                if not new and seq[new_pos] != key :
                    failed = True
                    break
                elif new :
                    seq[new_pos] = key
            if failed :
                break
        if failed :
            size_pattern += 1
            seq = ["?" for _ in range(size_pattern)]
    return seq


def anim_part1(p1, barcode, seq, k) :
    printer_width = 150
    printer_heigth = 80
    # s = "".join(seq)
    # for i in range(60) :
    #     screen.fill((0,0,0))
    #     text = my_font.render(f"Part 1 : {p1 + (0 if i < 30 else len(seq)):,}".replace(",", " "), False, WHITE)
    #     screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - (30 + printer_heigth/2))))

    #     text = my_font.render(f"Part 2 : {0:,}".replace(",", " "), False, WHITE)
    #     screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + (30 + printer_heigth/2))))

    #     if i < 30 :
    #         for j, c in enumerate(s) :
    #             text = my_font.render("r" if c == "?" else c, False, WHITE if c == "?" else col[c])
    #             screen.blit(text, (screen.get_width()/2 * (1+(30-i)/30) + j*15, screen.get_height()/2-10))
    #             pygame.draw.rect(screen, (0, 0, 0), (0, screen.get_height()/2 - printer_heigth/2, screen.get_width()/2 + printer_width/2, printer_heigth))
    #     else :
    #         for j, c in enumerate(barcode) :
    #             text = my_font.render(c, False, WHITE if (cs := s[j%len(s)]) == "?" else col[cs])
    #             screen.blit(text, (screen.get_width()/2 - printer_width/2 - (screen.get_width()/2 + 60*len(barcode))*(i-30)/60 + j*15, screen.get_height()/2-10))
    #             pygame.draw.rect(screen, (0, 0, 0), (screen.get_width()/2 - printer_width/2, screen.get_height()/2 - printer_heigth/2, screen.get_width()/2 + printer_width/2, printer_heigth))

    #     text = my_font.render("Printer", False, WHITE)
    #     screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2)))

    #     pygame.draw.rect(screen, WHITE, (screen.get_width()/2 - printer_width/2, screen.get_height()/2 - printer_heigth/2, printer_width, printer_heigth), 10)
    #     pygame.display.update()
    #     clock.tick(30 if k < 5 else 0)

def anim_part2(p1, p2, barcode, seq) :
    printer_width = 150
    printer_heigth = 80
    s = "".join(seq)
    for i in range(2000) :
        screen.fill((0,0,0))
        text = my_font.render(f"Part 1 : {p1:,}".replace(",", " "), False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - (30 + printer_heigth/2))))

        text = my_font.render(f"Part 2 : {p2 + (0 if i < 20 else len(seq)):,}".replace(",", " "), False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + (30 + printer_heigth/2))))

        if i < 20 :
            for j, c in enumerate(s) :
                text = my_font.render("r" if c == "?" else c, False, WHITE if c == "?" else col[c])
                screen.blit(text, (screen.get_width() - i/19 * (15*len(seq) + screen.get_width()/2) + j*15, screen.get_height()/2-10))
                pygame.draw.rect(screen, (0, 0, 0), (0, screen.get_height()/2 - printer_heigth/2, screen.get_width()/2 + printer_width/2, printer_heigth))
        else :
            for j, c in enumerate(barcode) :
                text = my_font.render(c, False, WHITE if (cs := s[j%len(s)]) == "?" else col[cs])
                screen.blit(text, (screen.get_width()/2 - printer_width/2 - (screen.get_width()/2 + 15*len(barcode))*(i-19)/1980 + j*15, screen.get_height()/2-10))
                pygame.draw.rect(screen, (0, 0, 0), (screen.get_width()/2 - printer_width/2, screen.get_height()/2 - printer_heigth/2, screen.get_width()/2 + printer_width/2, printer_heigth))

        text = my_font.render("Printer", False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2)))

        pygame.draw.rect(screen, WHITE, (screen.get_width()/2 - printer_width/2, screen.get_height()/2 - printer_heigth/2, printer_width, printer_heigth), 10)
        pygame.display.update()
        clock.tick(60)

def animate() :
    part1 = 0
    part2 = 0
    p2 = ""
    with open("input", encoding = "utf-8") as file :
        for k, lines in enumerate(file) :
            line = lines.split()[0]
            p2 += line
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN :
                    if event.key == pygame.K_ESCAPE :
                        return False
            pattern = compute_seq(line)
            anim_part1(part1, line, pattern, k)
            part1 += len(pattern)
    pattern = compute_seq(p2)
    anim_part2(part1, part2, p2, pattern)
    return True

run = True

while run :
    run = animate()
    if run :
        sleep(3)

pygame.quit()