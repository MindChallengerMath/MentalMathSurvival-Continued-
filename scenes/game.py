from PySide6.QtWidgets import (QWidget,
                              QLabel,
                              QLineEdit,
                              QPushButton,
                              QVBoxLayout,
                              QHBoxLayout,
                              QApplication
                              )
from PySide6.QtCore import (Qt,
                            QTimer)
from PySide6.QtGui import (QPixmap,
                           QTransform,
                           QShortcut,
                           QKeySequence,
                           QKeyEvent)
import random

class Game(QWidget):
    def __init__(self, operations, eyeball, difficultyMenu, sceneChanger):
        super().__init__()
        self.operations = operations
        self.eyeball = eyeball
        self.difficultyMenu = difficultyMenu
        self.sceneChanger = sceneChanger
        self.ground = 0.6
        self.defaultMaxNum = 10
        self.maxNum = self.defaultMaxNum
        self.running = False

        self.score = 0

        self.createEquation()

        self.scoreLabel = QLabel(f"Score: {self.score}")
        self.scoreLabel.setAlignment(Qt.AlignCenter)
        self.label = QLabel(self.equation)
        self.label.setAlignment(Qt.AlignCenter)

        self.survivor = QLabel(self)
        self.transform = QTransform().scale(-1, 1)
        self.leftSide = QPixmap("images/GoodGuy.png")
        self.rightSide = self.leftSide.transformed(self.transform)
        self.survivor.setPixmap(self.leftSide)
        self.survivorX = self.survivor.x()
        print(f"Survivor parent height: {self.survivor.parent().height()}")

        self.survivorW = self.survivor.parent().width() * 0.2
        self.survivorH = self.survivor.parent().height() / 4.8
        self.survivorX += 1

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setFocus(Qt.FocusReason.OtherFocusReason)
        self.userInput = QLineEdit()
        self.userInput.returnPressed.connect(self.enter)
        self.userInput.setAlignment(Qt.AlignCenter)

        self.survivorY = (self.survivor.parent().y() - (self.survivor.parent().y() - self.userInput.y()))
        self.survivor.setGeometry(0, 480, 50, 100)

        print(f"User input height: {self.userInput.height()}")
        self.a = QKeySequence()

        self.button = QPushButton("Enter")
        self.button.clicked.connect(self.enter)

        self.restartButton = QPushButton("Restart")
        self.restartButton.clicked.connect(self.restart)

        self.mainMenuButton = QPushButton("Main Menu")
        self.mainMenuButton.clicked.connect(self.mainMenu)

        self.timer = QTimer()
        self.timer.timeout.connect(self.enemyMovement)
        self.timer.timeout.connect(self.enemyAttack)
        self.timer.start(10)
        self.initUI()
        
    def initUI(self):
        self.bullet = QWidget(self.eyeball.bullet)
        self.vbox = QVBoxLayout()
        self.setLayout(self.vbox)

        self.vbox.addWidget(self.scoreLabel)
        self.vbox.addWidget(self.label)
        self.l = QHBoxLayout()
        self.vbox.addLayout(self.l)
        self.l.addWidget(self.survivor)
        self.l.addWidget(self.eyeball.character)
        self.vbox.addWidget(self.userInput)
        self.vbox.addWidget(self.button)
        self.l.addWidget(self.eyeball.bullet)
        

        self.hbox = QHBoxLayout()

        self.vbox.addLayout(self.hbox)
        self.hbox.addWidget(self.restartButton)
        self.restartButton.hide()
    
        self.hbox.addWidget(self.mainMenuButton)
        self.mainMenuButton.hide()
    
    def keyPressEvent(self, event):
        
        key = event.key()
        if key == Qt.Key.Key_D:
            self.survivor.setPixmap(self.rightSide)
            self.survivorW = self.survivor.parent().width() * 0.2
            self.survivorH = self.survivor.parent().height() / 4.8
            self.survivorY = (self.userInput.y() - self.survivorH)
            self.survivorX += 3
            self.survivor.setGeometry(self.survivorX, 
                                      self.survivorY, 
                                      self.survivorW, 
                                      self.survivorH)
            print()
            print("Press D")
            print(self.survivorX)
            print(self.survivorY)
            print(self.survivor.pos())
        elif key == Qt.Key.Key_A:
            self.survivorX -= 3
            self.survivorY = self.sceneChanger.stack.height() * self.ground
            self.survivor.setPixmap(self.leftSide)
            self.survivor.move(self.survivorX, self.survivorY)
    def enemyMovement(self):
        #print(self.eyeball.character.pos())
        #print(self.eyeball.character.width())
        self.survivorX = self.survivorX
        self.survivorY = self.survivorY
        self.survivor.move(self.survivorX, self.survivorY)
        if self.running == True:
            if self.eyeball.X >= self.eyeball.character.parent().width() - self.eyeball.character.width():
                self.eyeball.forward = False
                self.eyeball.move()
            elif self.eyeball.X <= 0:
                self.eyeball.forward = True
                self.eyeball.move()
            else:
                self.eyeball.move()
    def enemyAttack(self):
        #self.randomShot = random.randint(1, 100)
        #if self.randomShot == 1:
        #   self.eyeball.shoot()
        #    print(self.eyeball.bulletsOnScreen)
        #    print(self.eyeball.bullet.pos())
        #if self.eyeball.bulletsOnScreen.count(self.eyeball.bullet) >= 1:
        if self.running == True:
            self.bulletspeed = 1
            if self.eyeball.bulletY < 480:
                self.eyeball.bulletY += self.bulletspeed
                self.eyeball.bullet.setGeometry(self.eyeball.bulletX, self.eyeball.bulletY, 50, 50) 
            elif self.eyeball.bulletY >= 480:
                self.eyeball.bulletY = self.eyeball.Y
                self.eyeball.bulletX = self.eyeball.X
                self.bulletspeed = random.uniform(1, 2)
                self.eyeball.bullet.setGeometry(self.eyeball.bulletX, self.eyeball.bulletY, 50, 50) 
            #   self.eyeball.bulletsOnScreen.pop()
            #   self.vbox.removeWidget(self.eyeball.bulletsOnScreen[0])
            if self.eyeball.bulletY >= self.survivorY and self.eyeball.bulletX >= self.survivorX and self.eyeball.bulletX <= self.survivorX + 50:
                self.eyeball.bulletX = 0
                self.eyeball.bulletY = 0
                self.survivorX = 0
                self.lose()
           

    def enter(self, value=0):
        try:
            value = round(float(self.userInput.text()), 2)
            print(value)
            if value == self.answer:
                self.running = True
                print(self.running)
                self.score += 10 + self.difficultyMenu.difficulty * 0.9
                self.maxNum += self.difficultyMenu.difficulty
                self.userInput.clear()
                print(self.maxNum)
                self.scoreLabel.setText(f"Score: {self.score}")

                self.createEquation()
                self.label.setText(self.equation)
            else:
                self.lose()

        except ValueError:
            self.userInput.setText("This is not a number")
    def lose(self):
        self.running = False
        self.survivor.hide()
        self.eyeball.character.hide()
        self.eyeball.bullet.hide()
        self.scoreLabel.setText("You Lose")
        self.label.setText(f"Final Score: {self.score}")

        self.userInput.clear()
        self.userInput.hide()

        self.button.hide()

        self.restartButton.show()
        self.mainMenuButton.show()

    def restart(self):
        self.score = 0

        self.maxNum = self.defaultMaxNum

        self.survivor.show()
        self.eyeball.character.show()
        self.eyeball.bullet.show()

        self.createEquation()

        self.scoreLabel.setText(f"Score: {self.score}")
        self.label.setText(self.equation)

        self.restartButton.hide()
        self.mainMenuButton.hide()

        self.userInput.show()

        self.button.show()
    def mainMenu(self):

        self.restart()
        
        self.sceneChanger.changeScene(0)
            
    def createEquation(self):
        self.n1 = random.randint(1, self.maxNum)
        self.n2 = random.randint(2, self.maxNum)

        self.sign = random.choice(("+", "-", "*", "/"))

        if self.sign == "+":
            self.answer = round(self.operations.plus(self.n1, self.n2), 2)
        elif self.sign == "-":
            self.answer = round(self.operations.minus(self.n1, self.n2), 2)
        elif self.sign == "*":
            self.answer = round(self.operations.multiply(self.n1, self.n2), 2)
        else:
            self.answer = round(self.operations.divide(self.n1, self.n2), 2)

        self.equation = f"{self.n1} {self.sign} {self.n2}"




        