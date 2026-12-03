import pgzrun,random,pyautogui
print(pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
dino=Actor('velociraptor')
dino.pos=100,100
minotaur = Actor("minotaurwarrior.png")
minotaur.pos = 100,100
score=0
message='Guess the correct dinosaur'
gameover=False
def draw():
    screen.clear()
    screen.blit('yellowstonenationalpark.png',(-100,-200))
    dino.draw()
    minotaur.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text('score='+ str(score),(50,100))
def on_key_down(key):
    global score
    if key==keys.LEFT:
         minotaur.x-=10
    if key==keys.RIGHT:
        minotaur.x+=10
    if key==keys.UP:
         minotaur.y-=10
    if key==keys.DOWN:
         minotaur.y+=10
    if dino.colliderect(minotaur):
                    minotaur.x=random.randint(50,WIDTH-50 )
                    minotaur.y=random.randint(50,HEIGHT-50)
                    dino.x=random.randint(50,WIDTH-50 )
                    dino.y=random.randint(50,HEIGHT-50)
                    score=score+10
                      
def guessordie():
    global gameover,message
    message='gameover haha'
    gameover=True 
    
clock.schedule(guessordie,30)
pgzrun.go()






# need help with shooting and basketball