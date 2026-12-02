#!/usr/bin/env python3.10
import pygame
import numpy as np
from time import sleep

points = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}
def compute_dist(pred, next) :
    if pred == next :
        return 6
    else :
        return (points[next] - points[pred])%6

pygame.init()
screen = pygame.display.set_mode((500, 600))

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)
clock = pygame.time.Clock()

RED     = (255, 0, 0)
ORANGE  = (255, 165, 0)
YELLOW  = (255, 255, 0)
GREEN   = (0, 255, 0)
BLUE    = (0, 0, 255)
VIOLET  = (255, 0, 255)
WHITE   = (255, 255, 255)
enum_col = (RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET)

def update_screen(input, dist, pos, index, occ) :
    big_radius = 200
    small_radius = 150
    cur_angle = 2*np.pi*points[pos]/6
    next_angle = 2*np.pi*points[input[index]]/6
    speed = 30
    if next_angle <= cur_angle :
        next_angle = next_angle + 2*np.pi
    for j in range(speed) :
        screen.fill((0,0,0))
        for i, (k, v) in enumerate(occ.items()) :
            text = my_font.render(k, False, enum_col[i])
            screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6))))

            text = my_font.render(str(v), False, enum_col[i])
            screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6) + 30)))

        frame_angle = cur_angle + (next_angle-cur_angle)*j/speed
        pygame.draw.circle(screen, WHITE, (screen.get_width()/2 + small_radius * np.sin(frame_angle), screen.get_height()/2 - small_radius * np.cos(frame_angle)), 10)

        text = my_font.render(input[index+1:], False, WHITE)
        screen.blit(text, (screen.get_width()/2 + 20*(speed-j)/speed, 10))

        text = my_font.render(input[index], False, WHITE)
        screen.blit(text, (screen.get_width()/2 + big_radius * np.sin(2*np.pi*points[input[index]]/6) * j/speed, 10 + (screen.get_height()/2 - big_radius * np.cos(2*np.pi*points[input[index]]/6) - 10) * j/speed))

        text = my_font.render(f"Part 1 : {dist}", False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - 15)))

        text = my_font.render(f"Part 2 : 0", False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + 15)))

        pygame.display.update()
        clock.tick(120 if index < 5 or index > len(input)-2 else 0)

    screen.fill((0,0,0))
    for i, (k, v) in enumerate(occ.items()) :
        text = my_font.render(k, False, enum_col[i])
        screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6))))

        text = my_font.render(str(v+1) if k == input[index] else str(v), False, enum_col[i])
        screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6) + 30)))

    pygame.draw.circle(screen, WHITE, (screen.get_width()/2 + small_radius * np.sin(next_angle), screen.get_height()/2 - small_radius * np.cos(next_angle)), 10)

    text = my_font.render(input[index+1:], False, WHITE)
    screen.blit(text, (screen.get_width()/2, 10))

    text = my_font.render(f"Part 1 : {dist + compute_dist(pos, input[index])}", False, WHITE)
    screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - 15)))

    text = my_font.render(f"Part 2 : 0", False, WHITE)
    screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + 15)))

    pygame.display.update()

def update_part2(dist, pos, occ) :
    dist2 = 0
    big_radius = 200
    small_radius = 150
    cur_angle = 2*np.pi*points[pos]/6
    cur = "r"
    for step in range(0, -6, -1) :
        for j in range(60) :
            screen.fill((0,0,0))
            pygame.draw.circle(screen, WHITE, (screen.get_width()/2 + small_radius * np.sin(cur_angle), screen.get_height()/2 - small_radius * np.cos(cur_angle)), 10)

            for i, (k, v) in enumerate(occ.items()) :
                text = my_font.render(k, False, enum_col[i])
                screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6))))

                if i < 6+step and i > 0:
                    text = my_font.render(str(v), False, enum_col[i])
                    screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6) + 30)))
                elif i == 6+step or i == step:
                    text = my_font.render(str(v), False, enum_col[i])
                    screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * (60-j)/60 * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * (60-j)/60 * np.cos(2*np.pi*i/6) + 30 - j/4)))

            text = my_font.render(f"Part 1 : {dist}", False, WHITE)
            screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - 15)))
    
            text = my_font.render(f"Part 2 : {dist2}", False, WHITE)
            screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + 15)))

            pygame.display.update()
            clock.tick(120)

        if occ[list(points.keys())[step]] > 0 :
            if step == 0 :
                dist2 = 6*occ["r"]
            else :
                dist2 += compute_dist(cur, list(points.keys())[step]) + 6*(occ[list(points.keys())[step]]-1)
                cur = list(points.keys())[step]

        screen.fill((0,0,0))
        pygame.draw.circle(screen, WHITE, (screen.get_width()/2 + small_radius * np.sin(cur_angle), screen.get_height()/2 - small_radius * np.cos(cur_angle)), 10)

        for i, (k, v) in enumerate(occ.items()) :
            text = my_font.render(k, False, enum_col[i])
            screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6))))

            if i < 6+step and i > 0:
                text = my_font.render(str(v), False, enum_col[i])
                screen.blit(text, text.get_rect(center = (screen.get_width()/2 + big_radius * np.sin(2*np.pi*i/6), screen.get_height()/2 - big_radius * np.cos(2*np.pi*i/6) + 30)))

        text = my_font.render(f"Part 1 : {dist}", False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 - 15)))

        text = my_font.render(f"Part 2 : {dist2}", False, WHITE)
        screen.blit(text, text.get_rect(center = (screen.get_width()/2, screen.get_height()/2 + 15)))

        pygame.display.update()

def animate() :
    with open("input", encoding = "utf-8") as file :
        input = file.readline()
    index = 0
    occ = {key : 0 for key in points.keys()}
    dist = 0
    pos = "r"
    while index < len(input) :
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_ESCAPE :
                    return False
        update_screen(input, dist, pos, index, occ)
        next = input[index]
        dist += compute_dist(pos, next)
        pos = next
        occ[next] += 1
        index += 1
    update_part2(dist, pos, occ)
    return True

run = True

while run :
    run = animate()
    if run :
        sleep(3)

pygame.quit()