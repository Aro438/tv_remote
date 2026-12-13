from television import Television


class SmartTV(Television):
    """
    A tv that can do everything a normal tv can,
    plus go straight to a channel.
    """

    def __init__(self) -> None:
        """
        Sets up the smart tv like a normal tv.
        """
        super().__init__()

    def go_to_channel(self, channel: int) -> None:
        """
        Goes to a channel if the tv is on.
        It keeps going up a channel until it gets there.
        :param channel: the channel to go to
        :raises ValueError: if the channel is too low or too high
        """
        if channel < Television.MIN_CHANNEL or channel > Television.MAX_CHANNEL:
            raise ValueError
        if self.get_status():
            while self.get_channel() != channel:
                self.channel_up()
