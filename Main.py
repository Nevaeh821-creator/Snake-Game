import pygame
import random
# Initialize pygame
pygame.init()

# Set up display
WINDOW_WIDTH=600
WINDOW_HEIGHT=600


#Set game values
SNAKE_SIZE = 20
APPLE_SIZE = 20

head_x = WINDOW_WIDTH//2
head_y = WINDOW_HEIGHT//2

snake_dx = 0
snake_dy = 0
speed= 5

score = 0
gameover= False

FPS=30
clock=pygame.time.Clock()

display = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")
pick_up_sound = pygame.mixer.Sound("Eat.mp3")

font= pygame.font.SysFont("Comic sans",45)
score_text= font.render("Score: " +str(score), True,"Black","Blue")
score_rect= score_text.get_rect()
score_rect.topleft=(50,50)

gameover_text= font.render("Game Over" , True,"Black","Red") 
gameover_rect= gameover_text.get_rect()
gameover_rect.center=(300,300)

apple_coord = (500, 500, APPLE_SIZE, APPLE_SIZE)
apple_rect = pygame.draw.rect(display,"red", apple_coord)

head_coord = (head_x, head_y, SNAKE_SIZE, SNAKE_SIZE)
head_rect = pygame.draw.rect(display, "green", head_coord)
body_coords=[]
# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Detect window close
            running = False

        #Move the snake
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                snake_dx = -1*speed
                snake_dy = 0
            if event.key == pygame.K_RIGHT:
                snake_dx = speed
                snake_dy = 0
            if event.key == pygame.K_UP:
                snake_dx = 0
                snake_dy = -1*speed
            if event.key == pygame.K_DOWN:
                snake_dx = 0
                snake_dy = speed

    body_coords.insert(0,head_coord)
    body_coords.pop()
    head_x += snake_dx
    head_y += snake_dy
    head_coord = (head_x, head_y, SNAKE_SIZE, SNAKE_SIZE)

    if head_rect.left<0 or head_rect.right>WINDOW_WIDTH or head_rect.bottom>WINDOW_HEIGHT or head_rect.top<0:
        display.blit(gameover_text,gameover_rect)
        gameover= True
        pygame.display.update()

    if gameover:
        display.fill("Red")
        display.blit(gameover_text,gameover_rect)
        pygame.display.update()
        pygame.time.delay(2000)
        running= False

    if head_rect.colliderect(apple_rect):
        score=score+1
        pick_up_sound.play()
        apple_x= random.randint(0,WINDOW_WIDTH-APPLE_SIZE)
        apple_y= random.randint(0,WINDOW_HEIGHT-APPLE_SIZE)
        apple_coord= (apple_x, apple_y, APPLE_SIZE, APPLE_SIZE)
        body_coords.append(head_coord)

    score_text= font.render("Score: " +str(score), True,"Black","Red")

    # Fill the screen with a white background
    display.fill((255, 255, 255))
    display.blit(score_text,score_rect)
    for body in body_coords:
        pygame.draw.rect(display, "green", body)
    
    head_rect = pygame.draw.rect(display, "green", head_coord)
    apple_rect = pygame.draw.rect(display, "red", apple_coord)

    # Update display
    pygame.display.flip()
    clock.tick(FPS)
   
pygame.quit()
