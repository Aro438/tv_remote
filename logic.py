from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from gui import *
from smart_tv import SmartTV
from television import Television

CHANNEL_NAMES = ['News', 'Sports', 'Movies', 'Cartoons', 'Weather', 'Music']


class Logic(QMainWindow, Ui_MainWindow):
    """
    Connects the buttons to the tv and updates the window.
    """

    def __init__(self) -> None:
        """
        Sets up the window, makes the tv, and connects the buttons.
        """
        super().__init__()
        self.setupUi(self)
        self.tv = SmartTV()

        self.button_power.clicked.connect(lambda: self.power())
        self.button_mute.clicked.connect(lambda: self.mute())
        self.button_channel_up.clicked.connect(lambda: self.channel_up())
        self.button_channel_down.clicked.connect(lambda: self.channel_down())
        self.button_volume_up.clicked.connect(lambda: self.volume_up())
        self.button_volume_down.clicked.connect(lambda: self.volume_down())
        self.button_go.clicked.connect(lambda: self.go_to_channel())

        self.update_screen()

    def power(self) -> None:
        """
        Turns the tv on or off.
        """
        self.tv.power()
        self.label_message.setText('')
        self.update_screen()

    def mute(self) -> None:
        """
        Mutes or unmutes the tv.
        """
        self.tv.mute()
        self.check_power()
        self.update_screen()

    def channel_up(self) -> None:
        """
        Goes up one channel.
        """
        self.tv.channel_up()
        self.check_power()
        self.update_screen()

    def channel_down(self) -> None:
        """
        Goes down one channel.
        """
        self.tv.channel_down()
        self.check_power()
        self.update_screen()

    def volume_up(self) -> None:
        """
        Turns the volume up.
        """
        self.tv.volume_up()
        self.check_power()
        self.update_screen()

    def volume_down(self) -> None:
        """
        Turns the volume down.
        """
        self.tv.volume_down()
        self.check_power()
        self.update_screen()

    def go_to_channel(self) -> None:
        """
        Goes to the channel typed in the box.
        Shows a message if the tv is off or the channel is not right.
        """
        if self.tv.get_status():
            try:
                channel = int(self.input_channel.text().strip())
                self.tv.go_to_channel(channel)
                self.label_message.setText('')
                self.update_screen()
            except ValueError:
                self.label_message.setText(f'Enter a whole number from {Television.MIN_CHANNEL} '
                                           f'to {Television.MAX_CHANNEL}')
        else:
            self.label_message.setText('Turn the TV on first')
        self.input_channel.setText('')

    def check_power(self) -> None:
        """
        Shows a message if the tv is off, or clears it if the tv is on.
        """
        if self.tv.get_status():
            self.label_message.setText('')
        else:
            self.label_message.setText('Turn the TV on first')

    def update_screen(self) -> None:
        """
        Updates the picture, the channel name and the volume bar.
        """
        if self.tv.get_status():
            channel = self.tv.get_channel()
            # AI (Claude) helped with this line for the channel pictures
            self.label_screen.setPixmap(QPixmap(f'images/channel_{channel}.png'))
            self.label_channel.setText(f'Channel {channel} - {CHANNEL_NAMES[channel]}')
            if self.tv.get_muted():
                self.label_volume.setText('Volume: Muted')
            else:
                volume = self.tv.get_volume()
                bar = '■' * volume + '□' * (Television.MAX_VOLUME - volume)
                self.label_volume.setText(f'Volume: {bar} {volume}')
        else:
            # AI (Claude) helped with this line for the off screen picture
            self.label_screen.setPixmap(QPixmap('images/tv_off.png'))
            self.label_channel.setText('TV is off')
            self.label_volume.setText('Volume: Off')
