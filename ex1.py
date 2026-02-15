import pygame as pg
import sys

class AlienInvasion:
    def __init__(self):
        #Initialize Pygame Graphics
        pg.init()

        #Screen Settings
        self.screen = pg.display.set_mode((1920 , 1200))
        pg.display.set_caption("Alien Invasion")
        self.screen_rect = self.screen.get_rect()

        self.spongebob = pg.image.load("spongebob.bmp")
        self.image_rect = self.spongebob.get_rect()
        self.image_rect.center = self.screen_rect.center

        # Clock Settings
        self.clock = pg.time.Clock()
    
    def _update_screen(self):
        """Updates the screen with latest changes"""
        #Fill the screen with black background color to erase all past changes
        self.screen.fill("blue")
        self.screen.blit(self.spongebob, self.image_rect )
        pg.display.update()
    
    def run(self):
        while True:
            self._check_events()
            self._update_screen()
            self.clock.tick(120)
    
    def _check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()

ai = AlienInvasion()
ai.run()