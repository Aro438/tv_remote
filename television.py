class Television:
    """
    A tv with power, mute, volume and channel.
    """
    MIN_VOLUME = 0
    MAX_VOLUME = 10
    MIN_CHANNEL = 0
    MAX_CHANNEL = 5

    def __init__(self) -> None:
        """
        Sets the tv to off and not muted, with the lowest volume and channel.
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Turns the tv on or off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Mutes or unmutes the tv if it is on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Goes up one channel if the tv is on. After the last channel it goes back to the first one.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Goes down one channel if the tv is on. Before the first channel it goes to the last one.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Unmutes the tv and turns the volume up if the tv is on. It stops at the highest volume.
        """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Unmutes the tv and turns the volume down if the tv is on. It stops at the lowest volume.
        """
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def get_status(self) -> bool:
        """
        Gets if the tv is on or off.
        :return: True if on, False if off
        """
        return self.__status

    def get_muted(self) -> bool:
        """
        Gets if the tv is muted.
        :return: True if muted, False if not
        """
        return self.__muted

    def get_volume(self) -> int:
        """
        Gets the volume.
        :return: the volume
        """
        return self.__volume

    def get_channel(self) -> int:
        """
        Gets the channel.
        :return: the channel
        """
        return self.__channel

    def __str__(self) -> str:
        """
        Shows the tv info. The volume shows as 0 when the tv is muted.
        :return: the power, channel and volume as text
        """
        if self.__muted:
            volume: int = Television.MIN_VOLUME
        else:
            volume = self.__volume
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {volume}'
