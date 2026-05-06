import pygame

from time import sleep

pygame.mixer.init()
mixer = pygame.mixer.music
mixer.load('sound.ogg')
timer = int(input("Digite o tempo do metrônomo em bpm: "))
volume = 70
mixer.set_volume(volume / 100)


while True:
    mixer.play()
    sleep(60 / timer)