from pico2d import *
import game_world
import game_framework
import random
import common

class Ball:
    image = None

    def __init__(self, x = None, y = None):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x if x else random.randint(300, common.court.w - 300)
        self.y = y if y else random.randint(300, common.court.h - 300)
        self.w=self.image.w
        self.h=self.image.h

    def draw(self):
        sx = self.x - common.court.window_left
        sy = self.y - common.court.window_bottom
        self.image.draw(sx, sy)

    def update(self):
        pass

    def get_bb(self):
        return self.x - self.w/2, self.y - self.h/2, self.x + self.w/2, self.y + self.h/2

    def handle_collision(self, group, other):
        match group:
            case 'boy:ball':
                game_world.remove_object(self)