import sys
from sceneChanger import SceneChanger
from operations import Operations
from scenes.mainMenu import MainMenu
from scenes.difficultyMenu import DifficultyMenu
from scenes.game import Game
from characters import (Eyeball)
from  PySide6.QtWidgets import (QApplication)
from PySide6.QtGui import (QIcon)
WIDTH = 1000
HEIGHT = 600

if __name__ == "__main__":
  app = QApplication(sys.argv)
  sceneChanger = SceneChanger()
  height = sceneChanger.stack.height()
  operations = Operations()
  eyeball = Eyeball() 
  mainMenu = MainMenu(sceneChanger)
  difficultyMenu = DifficultyMenu(sceneChanger)
  game = Game(operations, eyeball, difficultyMenu, sceneChanger)
  #This puts the widgets into the index
  height = sceneChanger.stack.height()
  print(height) 
  sceneChanger.stack.insertWidget(0, mainMenu)
  sceneChanger.stack.insertWidget(1, difficultyMenu)
  sceneChanger.stack.insertWidget(2, game)
  sceneChanger.stack.setWindowTitle(f"{mainMenu.title}")
  sceneChanger.stack.setWindowIcon(QIcon("mentalMathSurvivalIcon.ico"))
  sceneChanger.stack.setGeometry(250, 100, WIDTH, HEIGHT)
  sceneChanger.stack.show()
  sys.exit(app.exec())