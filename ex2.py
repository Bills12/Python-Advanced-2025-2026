import pygame as pg
import sys

class Ship:
    """A class to manage the spaceship"""
    def __init__(self, game):
        """Initialize the ship and set it's starting position"""
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()

        # Load the ship image and get its rect
        self.image = pg.image.load("ship.bmp")
        self.rect = self.image.get_rect()

        # Put the ship at the bottom center of the screen
        self.rect.midbottom = self.screen_rect.midbottom

        # Movable ship settings
        self.moving_right = False   # Start the game without moving
        self.moving_left = False    # Start the game without moving
        self.moving_up = False      # Start the game without moving
        self.moving_down = False    # Start the game without moving

    def update_position(self):
        """Update the ship's position based on the moving flag"""
        if self.moving_right == True and self.rect.right < self.screen_rect.right:
            self.rect.x += self.settings.ship_speed
        if self.moving_left == True and self.rect.left > self.screen_rect.left:
            self.rect.x -= self.settings.ship_speed
        if self.moving_up == True and self.rect.up < self.screen_rect.up:
            self.rect.x += self.settings.ship_speed
        if self.moving_down == True and self.rect.down > self.screen_rect.down:
            self.rect.x -= self.settings.ship_speed

    def draw_ship(self):
        """Draw the ship at its current location"""
        self.screen.blit(self.image, self.rect)

class AlienInvasion:
    def __init__(self):
        pg.init()
    
        # Screen Settings
        self.screen = pg.display.set_mode((1920, 1200))
        pg.display.set_caption("Alien Invasion")

        # Clock Settings
        self.clock = pg.time.Clock()

        # Image Settings
        self.bg_image = pg.image.load("space_image.jpg")
        self.window_image = pg.image.load("ship.bmp")

        # Ship
        self.ship = Ship(self)

    def run(self):
        while True:
            self._check_events()
            self.ship.update_position()
            self._update_screen()
            self.clock.tick(160)

    def _check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            elif event.type == pg.K_DOWN:
                self._check_keydown_events(event)
            elif event.type == pg.K_UP:
                self._check_keyup_events(event)
            elif event.type == pg.K_LEFT:
                self._check_keyleft_events(event)
            elif event.type == pg.K_RIGHT:
                self._check_keyright_events(event)

    def _update_screen(self):
        self.screen.fill("black")
        self.screen.blit(self.bg_image, (0, 0))
        self.ship.draw_ship()
        pg.display.update()

    def _check_keydown_events(self, event):
        if event.key == pg.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pg.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pg.K_UP:
            self.ship.moving_up = True
        elif event.key == pg.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pg.K_ESCAPE:
            pg.quit()
            sys.exit

    def _check_keyup_events(self, event):
        if event.key == pg.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pg.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pg.K_UP:
            self.ship.moving_up = False
        elif event.key == pg.K_DOWN:
            self.ship.moving_down = False

ai = AlienInvasion()
ai.run()