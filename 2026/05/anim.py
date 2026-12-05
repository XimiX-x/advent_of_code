#!/usr/bin/env python3.10
import pygame
from time import sleep
import re

def dec_to_oct(n) :
    if n < 8 :
        return n
    rem = n%8
    return dec_to_oct((n-rem)//8) * 10 + rem

def compute_op(n, op) :
    match op :
        case "oct" :
            return dec_to_oct(n)
        case "bksp" :
            return n//10
        case var if var[0] == "*" :
            return n * int(op[1:])
        case var if var[0] == "/" :
            return n // int(op[1:])
        case var if match := re.match(r"(\d+)->(\d+)", var) :
            return int(str(n).replace(match.groups()[0], match.groups()[1]))
        case _ :
            return n * 10**(len(op)) + int(op)

def display_p1(buttons, speed, p1, p2, seq, end, seen, part1) :
    radius = 40
    gap = 15
    output = 0
    for j in range(2*end) :
        screen.fill((0,0,0))
        if j%2 :
            output = compute_op(output, buttons[seq[(j-1)//2]])
        for i, but in enumerate(buttons) :
            pygame.draw.circle(screen, LIGHT_BLUE if j%2 and i == seq[(j-1)//2] else NAVY, (gap * ((i%3)+1) + radius*(2*(i%3)+1), 40 + gap*((i//3)+1) + radius*(2*(i//3)+1)), radius)

            text = button_font.render(but, False, WHITE)
            screen.blit(text, text.get_rect(center = (gap * ((i%3)+1) + radius*(2*(i%3)+1), 40 + gap*((i//3)+1) + radius*(2*(i//3)+1))))

        text = display_font.render(str(output), False, RED if output in seen and not (not part1 and j == 2*end-1) else GREEN)
        screen.blit(text, text.get_rect(right=3*gap + 6*radius - 10, centery=20+gap/2))

        text = button_font.render("".join(map(lambda x : "["+buttons[x]+"], ", seq[:(j-1)//2 + 1])), False, WHITE)
        screen.blit(text, text.get_rect(left=gap , top=40 + 4*gap + 6*radius))

        text = my_font.render(f"Part 1 : {p1:,}".replace(",", " "), False, WHITE)
        screen.blit(text, text.get_rect(left = 4*gap + 6*radius, centery = 40 + 2*gap + 3*radius - 15))
        
        text = my_font.render(f"Part 2 : {p2:,}".replace(",", " "), False, WHITE)
        screen.blit(text, text.get_rect(left = 4*gap + 6*radius, centery = 40 + 2*gap + 3*radius + 15))
        pygame.display.update()
        clock.tick(speed)
    screen.fill((0,0,0))
    for i, but in enumerate(buttons) :
        pygame.draw.circle(screen, NAVY, (gap * ((i%3)+1) + radius*(2*(i%3)+1), 40 + gap*((i//3)+1) + radius*(2*(i//3)+1)), radius)

        text = button_font.render(but, False, WHITE)
        screen.blit(text, text.get_rect(center = (gap * ((i%3)+1) + radius*(2*(i%3)+1), 40 + gap*((i//3)+1) + radius*(2*(i//3)+1))))

    text = display_font.render(str(output), False, RED if output in seen and part1 else GREEN)
    screen.blit(text, text.get_rect(right=3*gap + 6*radius - 10, centery=20+gap/2))

    text = button_font.render("".join(map(lambda x : "["+buttons[x]+"], ", seq[:end])), False, WHITE)
    screen.blit(text, text.get_rect(left=gap , top=40 + 4*gap + 6*radius))

    text = my_font.render(f"Part 1 : {p1 + (output if part1 else 0):,}".replace(",", " "), False, WHITE)
    screen.blit(text, text.get_rect(left = 4*gap + 6*radius, centery = 40 + 2*gap + 3*radius - 15))
    
    text = my_font.render(f"Part 2 : {p2 + (output if output < 10000 else 0):,}".replace(",", " "), False, WHITE)
    screen.blit(text, text.get_rect(left = 4*gap + 6*radius, centery = 40 + 2*gap + 3*radius + 15))
    pygame.display.update()
    clock.tick(speed)
    return output

def animate() :
    buttons = []
    stack = []
    seen = set()
    seen.add(0)
    p1 = 0
    p2 = 0
    with open("input", encoding = "utf-8") as file :
        for lines in file :
            line = lines.split()
            buttons += list(map(lambda x : x[1:-1], line))
    input = [0 for i in range(3)]
    for i in range(3) :
        output = display_p1(buttons, 5, p1, p2, input, i+1, seen, True)
        if not output in seen :
            seen.add(output)
            p1 += output
            p2 += output if output < 10000 else 0
            if i == 2 and output < 10000:
                for i, button in enumerate(buttons) :
                    value = compute_op(output, button)
                    if value < 10000 and not value in seen :
                        stack.append((input + [i], True))
                # stack += list(map(lambda x : (input + [x], output), range(len(buttons))))

    nb_iter = 0
    while True :
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_ESCAPE :
                    return False
        k = len(input)-1
        while k > 0 and input[k] == len(buttons)-1 :
            input[k] = 0
            k -= 1
        input[k] += 1
        if input[0] == len(buttons) :
            break
        for j in range(k, len(input)) :
            output = display_p1(buttons, 5 if nb_iter < 4 else 0, p1, p2, input, j+1, seen, True)
            if not output in seen :
                seen.add(output)
                p1 += output
                p2 += output if output < 10000 else 0
                if j == 2 and output < 10000:
                    for i, button in enumerate(buttons) :
                        value = compute_op(output, button)
                        if value < 10000 and not value in seen :
                            stack.append((input + [i], True))
                    # stack += list(map(lambda x : (input + [x], output), range(len(buttons))))
        nb_iter += 1

    while len(stack) :
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_ESCAPE :
                    return False
        input, part1 = stack.pop()
        output = display_p1(buttons, 0, p1, p2, input, len(input), seen, False)
        if not part1 :
            p2 += output
        if part1 and not output in seen :
            p2 += output
            seen.add(output)
        for i, button in enumerate(buttons) :
            value = compute_op(output, button)
            if value < 10000 and not value in seen :
                seen.add(value)
                stack = [(input + [i], False)] + stack
        # if output < 10000 and not output in seen :
        #     seen.add(output)
        #     p2 += output
        #     stack = list(map(lambda x : (input + [x], output), range(len(buttons)))) + stack
    print(f"part1 : {p1}")
    print(f"part2 : {p2}")
    print(sum(seen))
    return True

pygame.init()
screen = pygame.display.set_mode((550, 400))
clock = pygame.time.Clock()

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)
display_font = pygame.font.Font("7segment.ttf", 50)
button_font = pygame.font.Font("ShareTechMono-Regular.ttf", 30)

WHITE = (255, 255, 255)
LIGHT_BLUE = (173, 216, 230)
NAVY = (0, 0, 128)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

run = True

while run :
    run = animate()
    if run :
        sleep(3)

pygame.quit()