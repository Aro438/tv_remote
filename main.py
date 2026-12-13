
from logic import *


def main() -> None:
    """
    Opens the TV Remote window.
    """
    application = QApplication([])
    window = Logic()
    window.setWindowTitle('TV Remote')
    window.setFixedSize(400, 530)
    window.show()
    application.exec()


if __name__ == '__main__':
    main()
