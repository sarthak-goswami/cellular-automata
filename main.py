import pygame
from pygame.locals import *


pygame.init()


window = pygame.display.set_mode((600, 600))

clock = pygame.time.Clock()
# array of cells
size_of_cell = 20
array_size = int(600/size_of_cell)

grid = [[0 for _ in range (array_size)] for _ in range (array_size)]
nb_grid = [[0 for _ in range (array_size)] for _ in range (array_size)]


running = True 
paused = False 
while running:
  loop = 0
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    elif event.type == pygame.KEYDOWN:
      if event.key == K_SPACE:
        paused = not paused
      elif event.key == K_c:
        grid = [[0 for _ in range (array_size)] for _ in range (array_size)]

    elif event.type==MOUSEBUTTONDOWN:
      grid[int(event.pos[0]/size_of_cell)][int(event.pos[1]/size_of_cell)]
      if grid[int(event.pos[0]/size_of_cell)][int(event.pos[1]/size_of_cell)]==0:
        grid[int(event.pos[0]/size_of_cell)][int(event.pos[1]/size_of_cell)]=1
      elif grid[int(event.pos[0]/size_of_cell)][int(event.pos[1]/size_of_cell)]==1:
        grid[int(event.pos[0]/size_of_cell)][int(event.pos[1]/size_of_cell)]=0
  x = 0
  y = 0
  while (y<600):
    while (x<600) :
      pygame.draw.rect(window, (255, 255, 255), 
    [x, y, size_of_cell, size_of_cell], 1)
      x=x+size_of_cell
    x=0
    y=y+size_of_cell
    for i in range (array_size):
      for j in range (array_size):
        if grid[i][j]==1:
          pygame.draw.rect(window, (251, 233, 43), 
              [i*size_of_cell, j*size_of_cell, size_of_cell-2, size_of_cell-2])
        else :
          pygame.draw.rect(window, (0, 0, 0), 
            [i*size_of_cell, j*size_of_cell, size_of_cell-2, size_of_cell-2])


  
  
  for i in range (array_size):
    for j in range (array_size):
      nb = 0
# Corner peices
      if i==0 and j==0:
        if grid[i][j+1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
        if grid[i+1][j+1]==1:
          nb=nb+1
      elif i==0 and j==array_size-1:
        if grid[i][j-1]==1:
          nb=nb+1
        if grid[i+1][j-1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
      elif i==array_size-1 and j==0:
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i-1][j+1]==1:
          nb=nb+1
        if grid[i][j+1]==1:
          nb=nb+1
      elif i==array_size-1 and j==array_size-1:
        if grid[i-1][j-1]==1:
          nb=nb+1
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i][j-1]==1:
          nb=nb+1
      
# edge peices 
      elif i==0:
        if grid[i][j-1]==1:
          nb=nb+1
        if grid[i][j+1]==1:
          nb=nb+1
        if grid[i+1][j-1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
        if grid[i+1][j+1]==1:
          nb=nb+1
      elif i==array_size-1:
        if grid[i-1][j-1]==1:
          nb=nb+1
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i-1][j+1]==1:
          nb=nb+1
        if grid[i][j-1]==1:
          nb=nb+1
        if grid[i][j+1]==1:
          nb=nb+1
      elif j==0:
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i-1][j+1]==1:
          nb=nb+1
        if grid[i][j+1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
        if grid[i+1][j+1]==1:
          nb=nb+1
      elif j==array_size-1:
        if grid[i-1][j-1]==1:
          nb=nb+1
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i][j-1]==1:
          nb=nb+1
        if grid[i+1][j-1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
      
# Center peices
      else :
        if grid[i-1][j-1]==1:
          nb=nb+1
        if grid[i-1][j]==1:
          nb=nb+1
        if grid[i-1][j+1]==1:
          nb=nb+1
        if grid[i][j-1]==1:
          nb=nb+1
        if grid[i][j+1]==1:
          nb=nb+1
        if grid[i+1][j-1]==1:
          nb=nb+1
        if grid[i+1][j]==1:
          nb=nb+1
        if grid[i+1][j+1]==1:
          nb=nb+1
      
      # print(nb)
      nb_grid[i][j]=nb
  new_grid = [[0 for _ in range (array_size)] for _ in range (array_size)]
  if not paused:
    for i in range (array_size):
      for j in range (array_size):
        if grid[i][j]==1:
          if nb_grid[i][j]<2:
            new_grid[i][j]=0
          elif nb_grid[i][j]>=4:
            new_grid[i][j]=0;
          else:
            new_grid[i][j]=1;
        else:
          if nb_grid[i][j]==3:
            new_grid[i][j]=1
          else:
            new_grid[i][j]=0
    # pygame.time.delay(3000);
    grid=new_grid
  clock.tick(6)
  

  pygame.display.update()


