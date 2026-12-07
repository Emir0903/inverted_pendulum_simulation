import pygame
import math

M = 1.0
m = 0.2
l = 3.0
g = 9.81
f0 = 7.5
h = 0.001
count = 16
th0 = math.radians(9)
cnt = True
width = 1000
height = 750
s = [0 , 0 , th0 , 0]

scale = 50
midx = width // 2
midy = height // 2

def derivs(s, f):
    x = s[0]
    dx = s[1]
    th = s[2]
    dth = s[3]

    Cos = math.cos(th)
    Sin = math.sin(th)

    ddx = (f + m*l*Sin*(dth**2) - m*g*Sin*Cos) / (M + m*Sin**2)
    ddth = (g*Sin - ddx*Cos) / l

    return [dx , ddx , dth , ddth]

def rk4(s , f , h):
    k1 = derivs(s , f)

    s1 = [0 , 0 , 0 , 0]
    for i in range (4):
        s1[i] = s[i] + h/2 * k1[i] 
    k2 = derivs(s1 , f)

    s2 = [0 , 0 , 0 , 0]
    for i in range (4): 
        s2[i] = s[i] + h/2 * k2[i]
    k3 = derivs(s2 , f)

    s3 = [0 , 0 , 0 , 0]   
    for i in range (4):
        s3[i] = s[i] + h * k3[i]
    k4 = derivs(s3 , f)

    s4 = [0 , 0 , 0 , 0]
    for i in range (4):
        s4[i] = s[i] + h/6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])

    return s4

pygame.init()

screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

font = pygame.font.SysFont("Times New Roman", 36)

mode = 0

while cnt:
    for event in pygame.event.get():        
        if event.type == pygame.QUIT:
            cnt = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            s = [0 , 0 , th0 , 0]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
            mode = (mode + 1) % 3

    if mode == 1:
       f = 16*(math.atan2(math.sin(s[2]), math.cos(s[2]))) + 7.12*s[3]
       text = font.render("Mode 1: Mod a / Half Auto", True, (0, 0, 0))
    elif mode == 2:
        f = 40*(math.atan2(math.sin(s[2]), math.cos(s[2]))) + 20*s[3] + 0.5*s[0] + 2*s[1]
        text = font.render("Mode 2: Mod b / Full Auto", True, (0, 0, 0))
    else:
        text = font.render("Mode 0: Manual", True, (0, 0, 0))
        key = pygame.key.get_pressed()
        f = 0
        if key[pygame.K_l]:
            f = -f0
        elif key[pygame.K_r]:
            f = f0
    
    for i in range(count):
        s = rk4(s , f , h)
    
    x = s[0]
    th = s[2]

    hx = midx + x * scale    # h means hinge
    hy = midy - 40

    bx = hx + l * math.sin(th) * scale # b means ball
    by = hy - l * math.cos(th) * scale

    screen.fill((255, 255, 255))
    pygame.draw.line(screen , (0 , 0 , 0) , (0 , midy) , (width , midy) , 2)
    pygame.draw.rect(screen , (50 , 100 , 200) , (hx - 40 , hy  , 80 , 40))
    pygame.draw.line(screen , (0 , 0 , 0) , (hx , hy) , (bx , by) , 4)
    pygame.draw.circle(screen , (200 , 50 , 50) , (int(bx) , int(by)) , 12)
    screen.blit(text, (10, 10))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()