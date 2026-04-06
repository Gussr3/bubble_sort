import os
import pygame
import random
import time


running = True 

white = (255, 255, 255)
WIDTH = 800
HEIGHT = 600
win_size = (WIDTH, HEIGHT)


win = pygame.display
window = pygame.display.set_mode(win_size)
pygame.display.set_caption("Press Q to quit")
num_of_data = 100
data_list = []
list_of_lists = [0, 0]

def stop():
    running = False 

def draw_graph_rectangles():
    # Calculate how wide each bar should be
    bar_width = WIDTH / num_of_data
    
    for i in range(num_of_data):

        x_pos = i * bar_width
        bar_height = random.randint(50, 400)
        pygame.draw.rect(window, white, (x_pos, HEIGHT - bar_height, bar_width - 0.01, bar_height))
        data_list.append(bar_height)
        
        
# 1. Setup data ONCE
draw_graph_rectangles() 

# 2. Main Loop
while running:
    # Handle events (so you can actually press Q to quit)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 3. Sort ONE step at a time
    for i in range(num_of_data - 1):
        if data_list[i] > data_list[i+1]:
            data_list[i], data_list[i+1] = data_list[i+1], data_list[i]
            
    # 4. Redraw the bars (so you see the sorting happen)
    window.fill((0, 0, 0)) # Wipe old bars
    for i, val in enumerate(data_list):
        pygame.draw.rect(window, white, (i * (WIDTH/num_of_data), HEIGHT - val, (WIDTH/num_of_data) - 2, val))
    


    pygame.display.update()
    
    
    pygame.time.Clock().tick(5) 


        

        


