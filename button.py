import pygame.font

class Button:
    def __init__(self, ai_game, msg):
        self.screen = ai_game.screen
        self.screen_rect = self. screen.get_rect()

        self.base_color = (0, 255, 0)
        self.highlighted_color = (0, 100, 0)
        self.msg = msg

        self.width, self.height = 200, 50
        self.button_color = (0, 255, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        # повідомлення на кнопці треба показати лише 1 раз
        self._prep_msg()

    def _prep_msg(self):
        # перетворити текст на зображення та розмістити по центру кнопки
        self.msg_image = self.font.render(self.msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def _update_msg_position(self):
        self.msg_image_rect.center = self.rect.center

    def set_highlighted_color(self):
        self.button_color = self.highlighted_color
        self._prep_msg()

    def set_base_color(self):
        self.button_color = self.base_color
        self._prep_msg()

    def draw_button(self):
        # намалювати порожню кнопку, а тоді - повідомлення
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)


