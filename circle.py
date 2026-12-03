import pgzrun,random
WIDTH,HEIGHT=400,400
def draw():
   rad=250
   r=0
   g=250
   b=random.randint(0,255)
   for i in range(25):
      screen.draw.filled_circle((200,200),rad,(r,g,b))
      rad-=i
      r+=10
      g-=10
pgzrun.go()