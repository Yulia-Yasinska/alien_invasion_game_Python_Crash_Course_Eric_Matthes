import pygame

class Ship:
    def __init__(self, ai_game):
        # ініціалізувати й задати позицію корабля
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        # завантажити зображення й вказати його рект
        self.image = pygame.image.load('images/ship.bmp')
        self.rect = self.image.get_rect()

        # створювати кожен новий корабель внизу, по центру
        self.rect.midbottom = self.screen_rect.midbottom

        # Дозволити десяткове значення
        self.x = float(self.rect.x)

        # індикатор руху
        self.moving_right = False
        self.moving_left = False

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        self.rect.x = self.x


    def blitme(self):
        # намалювати корабель у його поточному розташуванні
        self.screen.blit(self.image, self.rect)