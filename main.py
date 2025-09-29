import arcade
import random

from arcade import check_for_collision_with_lists, check_for_collision_with_list

SCREEN_WIDTH = 1800
SCREEN_HEIGHT = 800
SCREEN_TITLE = 'Звездные Войны'


class Laser(arcade.Sprite):
    def __init__(self, filename):
        super().__init__(filename=filename, scale=0.5)
        self.change_y = 70
        arcade.play_sound(okno.mymusic1, volume=0.5)


class Wragi(arcade.Sprite):
    def __init__(self, filename):
        super().__init__(filename=filename, scale=0.25, )
        self.change_y = 10

    def update(self):
        self.center_y -= self.change_y
        if self.top < 0:
            self.bottom = SCREEN_HEIGHT
            self.center_x = random.randint(0, SCREEN_WIDTH)
            okno.lives -= 1

class Falcon(arcade.Sprite):
    def __init__(self, filename):
        super().__init__(filename=filename, scale=0.5)

        pass


class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, fullscreen=False)
        self.wragi = 2
        self.lives = 3
        self.gameOver = False

        self.mymusic1 = arcade.load_sound("laser.mp3")
        self.spriteList = arcade.SpriteList()
        self.spriteList1 = arcade.SpriteList()
        self.set_mouse_visible(False)
        self.background = arcade.load_texture('8035930c-04d5-4574-8d91-f684f9704ea3.jpg')
        self.gameover = arcade.load_texture('gameover.png.')
        self.background1 = arcade.load_texture('i (1).webp')
        self.boss()
        self.falcon_sprite = Falcon('сокол.png')
        self.falcon_sprite.center_x = SCREEN_WIDTH // 2
        self.falcon_sprite.center_y = SCREEN_HEIGHT // 2

    def boss(self):
        for i in range(self.wragi):
            wrag = Wragi('Враги.png')
            wrag.center_y = SCREEN_HEIGHT
            wrag.center_x = random.randint(0, SCREEN_WIDTH)
            self.spriteList1.append(wrag)

    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int):
        if not self.gameOver:
            self.falcon_sprite.center_x = x
            self.falcon_sprite.center_y = y

    def setup(self):
        pass

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int):
        if button == arcade.MOUSE_BUTTON_LEFT:
            laser = Laser(filename='лезер.png')
            laser.center_x = self.falcon_sprite.center_x
            laser.center_y = self.falcon_sprite.top

            self.spriteList.append(laser)

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rectangle(self.width // 2, self.height // 2, self.width + 100, height=self.height,
                                      texture=self.background)
        arcade.draw_texture_rectangle(self.width // 2, self.height // 2, self.width + 100, height=self.height,
                                      texture=self.background1, alpha=170)

        self.falcon_sprite.draw()
        self.spriteList.draw()
        self.spriteList1.draw()

        arcade.draw_text(f"Жизни: {self.lives}", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 20)

        if self.gameOver:
            arcade.draw_texture_rectangle(self.width // 2, self.height // 2, self.width / 2, height=self.height / 2,
                                          texture=self.gameover)



    def on_update(self, delta_time: float):
        if not self.gameOver:

            self.spriteList.update()
            self.spriteList1.update()
            for laser in self.spriteList:
                hitList = check_for_collision_with_list(laser, self.spriteList1)
                if len(hitList):
                    for w in hitList:
                        w.kill()
                        laser.kill()
            if len(self.spriteList1) == 0:
                self.wragi += 1
                self.boss()
            if self.lives <= 0:
                self.lives = 0
                self.gameOver = True
    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.ESCAPE:
            self.close()

    def on_key_release(self, symbol: int, modifiers: int):
        pass


okno = MyGame(width=SCREEN_WIDTH, height=SCREEN_HEIGHT, title=SCREEN_TITLE)
arcade.run()