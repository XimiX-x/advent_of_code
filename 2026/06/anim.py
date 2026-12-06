#!/usr/bin/env python3.10
import pygame
from collections import defaultdict
import numpy as np
from time import sleep

def prod_scal(A, x) :
    return [[x * aij for aij in ai] for ai in A]

def prod_mat(A, B) :
    res = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(res)) :
        for j in range(len(res[i])) :
            index = 0
            for ki in range(len(A)) :
                index += A[i][ki] * B[ki][j]
            res[i][j] = index
    return res

def mat_2_inv(A) :
    det = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    B = [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
    return prod_scal(B, 1/det)

def anim_graph(random_pos, placed, connexions, id_moving, speed) :
    radius = 6
    gap = 1.5
    nb_frame = 60 if speed else 4
    l = list(connexions.items())
    size = int(np.sqrt(len(l)))
    l.sort(key = lambda x : int(x[0]))
    for j in range(nb_frame+1) :
        screen.fill((0, 0, 0))
        for id, neighbors in l :
            middle = False
            if not id in placed :
                coord = random_pos[id]
            elif id == id_moving :
                x, y = placed[id]
                x_end, y_end = 10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap)
                x_deb, y_deb = random_pos[id]
                coord = (x_end*j/nb_frame + (nb_frame-j)/nb_frame*x_deb, y_end*j/nb_frame + (nb_frame-j)/nb_frame*y_deb)
            else :
                x, y = placed[id]
                coord = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
                if x == size//2 and y == size//2 :
                    middle = True
            for n in neighbors :
                if int(n) > int(id) :
                    if not n in placed :
                        x_n, y_n = random_pos[n]
                    elif n == id_moving :
                        x, y = placed[n]
                        x_end, y_end = 10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap)
                        x_deb, y_deb = random_pos[n]
                        x_n, y_n = (x_end*j/nb_frame + (nb_frame-j)/nb_frame*x_deb, y_end*j/nb_frame + (nb_frame-j)/nb_frame*y_deb)
                    else :
                        x, y = placed[n]
                        x_n, y_n = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
                    pygame.draw.line(screen, WHITE, coord, (x_n, y_n))
            if middle :
                col = RED
            elif id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            elif id == "2026" :
                col = VIOLET
            else :
                col = BLUE
            pygame.draw.circle(screen, col, coord, radius)
        pygame.display.update()
        clock.tick(0)

def anim_transi(placed, connexions, known_coord) :
    radius = 6
    gap = 1.5
    nb_frame = 60
    l = list(connexions.items())
    size = int(np.sqrt(len(l)))
    l.sort(key = lambda x : int(x[0]))
    for j in range(nb_frame+1) :
        screen.fill((0, 0, 0))
        for id, neighbors in l :
            middle = False
            x, y = placed[id]
            coord = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
            if x == size//2 and y == size//2 :
                middle = True
            for n in neighbors :
                if int(n) > int(id) :
                    x, y = placed[n]
                    x_n, y_n = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
                    pygame.draw.line(screen, WHITE, coord, (x_n, y_n))
            if middle :
                col = RED
            elif id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            elif id == "2026" :
                col = VIOLET
            else :
                col = BLUE
            pygame.draw.circle(screen, col, coord, radius)
        end_x = j/nb_frame*(screen.get_width()-10)
        pygame.draw.line(screen, WHITE, (0, screen.get_height()-(10+gap+radius)), (end_x, screen.get_height()-(10+gap+radius)))
        pygame.draw.polygon(screen, WHITE, ((end_x-3, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)-5), (end_x+10, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)+5)))
        end_y = (nb_frame-j)/nb_frame*(screen.get_height()) + 10
        pygame.draw.line(screen, WHITE, (10+gap+radius, screen.get_height()), (10+gap+radius, end_y))
        pygame.draw.polygon(screen, WHITE, ((10+gap+radius, end_y+3), (10+gap+radius-5, end_y+10), (10+gap+radius, end_y-10), (10+gap+radius+5, end_y+10)))

        for id, (x, y) in known_coord.items() :
            if id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            x, y = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
            pygame.draw.line(screen, col, (x-5, y-5), (x+5, y+5)) # type: ignore
            pygame.draw.line(screen, col, (x+5, y-5), (x-5, y+5)) # type: ignore
        
        pygame.display.update()
        clock.tick(60)

def anim_rota(placed, connexions, known_coord) :
    radius = 6
    gap = 1.5
    nb_frame = 60
    center_id = ""
    l = list(connexions.items())
    size = int(np.sqrt(len(l)))
    center = (10 + (2*(size//2)+1)*(radius+gap), screen.get_height() - 10 - (2*(size//2)+1)*(radius+gap))
    l.sort(key = lambda x : int(x[0]))
    for j in range(nb_frame+1) :
        center_j = center[0]*(nb_frame-j)/nb_frame + (10 + (2*40+1)*(radius+gap))*j/nb_frame, center[1]*(nb_frame-j)/nb_frame + (screen.get_height() - 10 - (2*46+1)*(radius+gap))*j/nb_frame
        screen.fill((0, 0, 0))

        for id, (x, y) in known_coord.items() :
            if id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            x, y = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
            pygame.draw.line(screen, col, (x-5, y-5), (x+5, y+5)) # type: ignore
            pygame.draw.line(screen, col, (x+5, y-5), (x-5, y+5)) # type: ignore

        for id, neighbors in l :
            middle = False
            x, y = placed[id]
            coord = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))

            dx = coord[0]-center[0]
            dy = coord[1]-center[1]
            theta = np.atan2(dy, dx) + np.pi*j/nb_frame
            dist = np.sqrt(dx**2 + dy**2)

            coord = (center_j[0] + dist*np.cos(theta), center_j[1] + dist*np.sin(theta))

            if x == size//2 and y == size//2 :
                middle = True
            for n in neighbors :
                if int(n) > int(id) :
                    x, y = placed[n]
                    x_n, y_n = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))

                    dx = x_n-center[0]
                    dy = y_n-center[1]
                    theta = np.atan2(dy, dx) + np.pi*j/nb_frame
                    dist = np.sqrt(dx**2 + dy**2)
        
                    x_n, y_n = (center_j[0] + dist*np.cos(theta), center_j[1] + dist*np.sin(theta))
                    pygame.draw.line(screen, WHITE, coord, (x_n, y_n))
            if middle :
                col = RED
                center_id = id
            elif id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            elif id == "2026" :
                col = VIOLET
            else :
                col = BLUE
            pygame.draw.circle(screen, col, coord, radius)
        end_x = (screen.get_width()-10)
        pygame.draw.line(screen, WHITE, (0, screen.get_height()-(10+gap+radius)), (end_x, screen.get_height()-(10+gap+radius)))
        pygame.draw.polygon(screen, WHITE, ((end_x-3, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)-5), (end_x+10, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)+5)))
        end_y = 10
        pygame.draw.line(screen, WHITE, (10+gap+radius, screen.get_height()), (10+gap+radius, end_y))
        pygame.draw.polygon(screen, WHITE, ((10+gap+radius, end_y+3), (10+gap+radius-5, end_y+10), (10+gap+radius, end_y-10), (10+gap+radius+5, end_y+10)))

        pygame.display.update()
        clock.tick(60)
    coord_2026 = (10 + (2*44+1)*(radius+gap), screen.get_height() - 10 - (2*37+1)*(radius+gap))
    nb_frame = 30
    for j in range(nb_frame+1) :
        center_j = 10 + (2*40+1)*(radius+gap), screen.get_height() - 10 - (2*46+1)*(radius+gap)
        screen.fill((0, 0, 0))

        for id, (x, y) in known_coord.items() :
            if id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            x, y = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))
            pygame.draw.line(screen, col, (x-5, y-5), (x+5, y+5)) # type: ignore
            pygame.draw.line(screen, col, (x+5, y-5), (x-5, y+5)) # type: ignore

        for id, neighbors in l :
            middle = False
            x, y = placed[id]
            coord = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))

            dx = coord[0]-center[0]
            dy = coord[1]-center[1]
            theta = np.atan2(dy, dx) + np.pi
            dist = np.sqrt(dx**2 + dy**2)

            coord = (center_j[0] + dist*np.cos(theta), center_j[1] + dist*np.sin(theta))

            if x == size//2 and y == size//2 :
                middle = True
            for n in neighbors :
                if int(n) > int(id) :
                    x, y = placed[n]
                    x_n, y_n = (10 + (2*x+1)*(radius+gap), screen.get_height() - 10 - (2*y+1)*(radius+gap))

                    dx = x_n-center[0]
                    dy = y_n-center[1]
                    theta = np.atan2(dy, dx) + np.pi
                    dist = np.sqrt(dx**2 + dy**2)
        
                    x_n, y_n = (center_j[0] + dist*np.cos(theta), center_j[1] + dist*np.sin(theta))
                    pygame.draw.line(screen, WHITE, coord, (x_n, y_n))
            if middle :
                col = RED
            elif id == "1" :
                col = ORANGE
            elif id == "2" :
                col = GREEN
            elif id == "3" :
                col = YELLOW
            elif id == "2026" :
                col = VIOLET
            else :
                col = BLUE
            pygame.draw.circle(screen, col, coord, radius)
        end_x = (screen.get_width()-10)
        pygame.draw.line(screen, WHITE, (0, screen.get_height()-(10+gap+radius)), (end_x, screen.get_height()-(10+gap+radius)))
        pygame.draw.polygon(screen, WHITE, ((end_x-3, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)-5), (end_x+10, screen.get_height()-(10+gap+radius)), (end_x-10, screen.get_height()-(10+gap+radius)+5)))
        end_y = 10
        pygame.draw.line(screen, WHITE, (10+gap+radius, screen.get_height()), (10+gap+radius, end_y))
        pygame.draw.polygon(screen, WHITE, ((10+gap+radius, end_y+3), (10+gap+radius-5, end_y+10), (10+gap+radius, end_y-10), (10+gap+radius+5, end_y+10)))

        start_x = coord_2026[0] * (nb_frame-j)/nb_frame + (10+gap+radius)/2*j/nb_frame
        start_y = coord_2026[1] * (nb_frame-j)/nb_frame + (screen.get_height() - (10+gap+radius)/2)*j/nb_frame
        pygame.draw.line(screen, VIOLET, (start_x, coord_2026[1]), (start_x + 10+gap+radius, coord_2026[1]))
        pygame.draw.line(screen, VIOLET, (coord_2026[0], start_y), (coord_2026[0], start_y - (10+gap+radius)))

        pygame.display.update()
        clock.tick(60)

    text = my_font.render("44", False, VIOLET)
    screen.blit(text, text.get_rect(center = (coord_2026[0], start_y - (10+gap+radius) - 15))) # type: ignore

    text = my_font.render("37", False, VIOLET)
    screen.blit(text, text.get_rect(left = start_x + 10+radius+gap + 10, centery = coord_2026[1])) # type: ignore

    text = my_font.render("Center : " + center_id, False, RED)
    screen.blit(text, text.get_rect(left = 2*(10+gap+radius), bottom = screen.get_height() - 2*(10+gap+radius)))
    pygame.display.update()

def animate() :
    connexions = defaultdict(list)
    random_pos = {}
    with open("input", encoding = "utf-8") as file :
        for lines in file :
            line = lines.split()[0]
            cut = line.split("-")
            start = cut[0]
            end = cut[1].split(",")
            for e in end :
                if not start in random_pos.keys() :
                    random_pos[start] = (np.random.randint(750, 995), np.random.randint(6, 995))
                if not e in random_pos.keys() :
                    random_pos[e] = (np.random.randint(750, 995), np.random.randint(6, 995))
                connexions[start].append(e)
                connexions[e].append(start)
    size = int(np.sqrt(len(list(connexions.keys()))))
    grid = [[None for _ in range(size)] for _ in range(size)]

    placed = {}
    coord = {}
    ids = ["1", "2", "3", "2026"]
    for k, v in connexions.items() :
        if len(v) == 2 :
            grid[0][0] = k
            grid[0][1] = v[1]
            grid[1][0] = v[0]

            placed[k] = (0, 0)
            anim_graph(random_pos, placed, connexions, k, 60)
            placed[v[1]] = (0, 1)
            anim_graph(random_pos, placed, connexions, v[1], 60)
            placed[v[0]] = (1, 0)
            anim_graph(random_pos, placed, connexions, v[0], 60)

            if k in ids :
                coord[k] = (0, 0)
            if v[0] in ids :
                coord[v[0]] = (0, 1)
            if v[1] in ids :
                coord[v[1]] = (1, 0)
            break

    diag = 1
    while diag < size -1 :
        for j in range(diag + 1) :
            if j == 0 :
                v1 = grid[0][diag]
                v2 = grid[1][diag-1]
                for k in connexions[v1] :
                    if k in connexions[v2] :
                        if k != grid[0][diag-1] :
                            grid[1][diag] = k
                            placed[k] = (1, diag)
                            anim_graph(random_pos, placed, connexions, k, 60 if diag < 2 else 0)
                            if k in ids :
                                coord[k] = (1, diag)
                    else :
                        grid[0][diag+1] = k
                        placed[k] = (0, diag+1)
                        anim_graph(random_pos, placed, connexions, k, 60 if diag < 2 else 0)
                        if k in ids :
                            coord[k] = (0, diag+1)
            elif j == diag :
                v = grid[j][0]
                for k in connexions[v] :
                    if k != grid[j-1][0] and k != grid[j][1] :
                        grid[j+1][0] = k
                        placed[k] = (j+1, 0)
                        anim_graph(random_pos, placed, connexions, k, 60 if diag < 2 else 0)
                        if k in ids :
                            coord[k] = (j+1, 0)
                        break
            else :
                v = grid[j][diag-j]
                for k in connexions[v] :
                    if k != grid[j-1][diag-j] and k != grid[j][diag-j-1] and k != grid[j][diag-j+1] :
                        grid[j+1][diag-j] = k
                        placed[k] = (j+1, diag-j)
                        anim_graph(random_pos, placed, connexions, k, 60 if diag < 2 else 0)
                        if k in ids :
                            coord[k] = (j+1, diag-j)
                        break
        diag += 1

    while diag < 2*size -2 :
        for j in range(2*size -diag -2) :
            if j == 0 :
                v1 = grid[diag-size+1][-1]
                v2 = grid[diag-size+2][-2]
                for k in connexions[v1] :
                    if k in connexions[v2] :
                        if k != grid[diag-size+1][-2] :
                            grid[diag-size+2][-1] = k
                            placed[k] = (diag-size+2, size-1)
                            anim_graph(random_pos, placed, connexions, k, 0)
                            if k in ids :
                                coord[k] = (diag-size+2, size-1)
                            break
            else :
                v = grid[diag-size+j+1][-j-1]
                for k in connexions[v] :
                    if k != grid[diag-size+j][-j-1] and k != grid[diag-size+j+1][-j-2] and k != grid[diag-size+j+1][-j] :
                        grid[diag -size +j +2][-j-1] = k
                        placed[k] = (diag-size+j+2, size-j-1)
                        anim_graph(random_pos, placed, connexions, k, 0)
                        if k in ids :
                            coord[k] = (diag -size +j +2, size-j-1)
                        break
        diag += 1

    known_coord = {"1" : (47, 30), "2" : (29, 59), "3" : (56, 35)}

    anim_transi(placed, connexions, known_coord)
    anim_rota(placed, connexions, known_coord)

    A = [
            [known_coord["1"][0] - known_coord["2"][0], known_coord["1"][0] - known_coord["3"][0]],
            [known_coord["1"][1] - known_coord["2"][1], known_coord["1"][1] - known_coord["3"][1]]
        ]

    B = [
            [coord["1"][0] - coord["2"][0], coord["1"][0] - coord["3"][0]],
            [coord["1"][1] - coord["2"][1], coord["1"][1] - coord["3"][1]]
        ]

    X = prod_mat(A, mat_2_inv(B))
    dx = coord[ids[-1]][0] - coord["1"][0]
    dy = coord[ids[-1]][1] - coord["1"][1]

    p1 = grid[size//2][size//2]
    p2 = (known_coord["1"][0] + X[0][0]*dx + X[0][1]*dy, known_coord["1"][1] + X[1][0]*dx + X[1][1]*dy)

    print(f"part1 : {p1}")
    print(f"part2 : {p2}")
    return True

pygame.init()
screen = pygame.display.set_mode((1000, 1000))
clock = pygame.time.Clock()

pygame.font.init()
my_font = pygame.font.SysFont('arial', 25)

WHITE = (255, 255, 255)
RED     = (255, 0, 0)
ORANGE  = (255, 165, 0)
YELLOW  = (255, 255, 0)
GREEN   = (0, 255, 0)
BLUE    = (0, 0, 255)
VIOLET  = (255, 0, 255)

run = True

while run :
    run = animate()
    if run :
        sleep(3)

pygame.quit()