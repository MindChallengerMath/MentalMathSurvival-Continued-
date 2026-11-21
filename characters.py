from PySide6.QtWidgets import (QLabel)
from PySide6.QtGui import (QPixmap)
import random
class Characters(QLabel):
    def __init__(self):
        super().__init__()
        self.isAlive = True
        self.X = 0
        self.Y = 0
        self.forward = True
        self.model = QPixmap("images/GoodGuy.png")
        self.character = QLabel()
        self.character.setPixmap(self.model)
        self.HEIGHT = 100
        self.WIDTH = 100
        self.bulletModel = QPixmap("images/bullet.png")
        self.bullet = QLabel()
        self.bullet.setPixmap(self.bulletModel)
        self.bulletX = 0
        self.bulletY = 0
        self.bulletsOnScreen = []
    def move(self):
        if self.isAlive == True:
            if self.forward == True:
                self.X += 1
                self.character.setGeometry(self.X, self.Y, self.HEIGHT, self.WIDTH)
            elif self.forward == False:
                self.X -= 1
                self.character.setGeometry(self.X, self.Y, self.HEIGHT, self.WIDTH)
    def shoot(self):
        self.bulletsOnScreen.append(self.bullet)
        self.bulletsOnScreen[-1].setGeometry(self.bulletX, self.bulletY, 50, 50)
class Eyeball(Characters):
    def __init__(self):
        super().__init__()
        self.eyeball = "images/eyeballgunner.png"
        self.model = QPixmap(self.eyeball)
        self.character.setPixmap(self.model)
        self.character.setGeometry(self.X, self.Y, self.HEIGHT, self.WIDTH)

