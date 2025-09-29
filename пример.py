import arcade

SCREEN_WIDTH = 1800
SCREEN_HEIGHT = 800
SCREEN_TITLE = 'Звездные Войны'

class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)

        self.background = arcade.load_texture('8035930c-04d5-4574-8d91-f684f9704ea3.jpg')
        self.background1 = arcade.load_texture('i (1).webp')

        self.falcon_x = SCREEN_WIDTH // 2
        self.falcon_y = SCREEN_HEIGHT // 2
        self.speed = 5

    def setup(self):
        pass

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rectangle(self.width // 2, self.height // 2, self.width + 100, height=self.height,
                                      texture=self.background)
        arcade.draw_texture_rectangle(self.width // 2, self.height // 2, self.width + 100, height=self.height,
                                      texture=self.background1, alpha=170)
        arcade.draw_rectangle_filled(self.falcon_x, self.falcon_y, 50, 50, arcade.color.GOLDENROD)

    def on_update(self, delta_time: float):
        pass

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.W or symbol == arcade.key.UP:
            self.falcon_y += self.speed
        elif symbol == arcade.key.S or symbol == arcade.key.DOWN:
            self.falcon_y -= self.speed
        elif symbol == arcade.key.A or symbol == arcade.key.LEFT:
            self.falcon_x -= self.speed
        elif symbol == arcade.key.D or symbol == arcade.key.RIGHT:
            self.falcon_x += self.speed

    def on_key_release(self, symbol: int, modifiers: int):
        pass


okno = MyGame(width=SCREEN_WIDTH, height=SCREEN_HEIGHT, title=SCREEN_TITLE)
arcade.run()