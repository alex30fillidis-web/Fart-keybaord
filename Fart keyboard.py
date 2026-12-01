from playsound3 import playsound
from pynput import keyboard as kbr
import threading
import random 
import os

path = os.path.dirname(__file__)
#paths
fart1 = os.path.join(path, 'fart-01.wav')
fart2 = os.path.join(path, 'fart-02.wav')
fart3 = os.path.join(path, 'funny-fart-fx.wav')
def play_sound():
    cool = random.randint(1, 3)
    if cool == 1:
         playsound(fart1)
    elif cool == 2:
         playsound(fart2)
    elif cool == 3:
         playsound(fart3)
    
         
         
         #keyboard listen

def funnyhaha(key):
    threading.Thread(target=play_sound, daemon=True).start()

with kbr.Listener(on_press=funnyhaha) as listener:
    listener.join()
