### System ###
from pprint import pformat


class Pattern(list):
    useRunningStatus = True

    def __init__(self, tracks=None, resolution=220, format=1, tick_relative=True):
        self.format = format
        self.resolution = resolution
        self.tick_relative = tick_relative
        super().__init__(tracks or [])

    def __repr__(self):
        return f"midi.Pattern(format={self.format!r}, resolution={self.resolution!r}, tracks=\\\n{pformat(list(self))})"

    def make_ticks_abs(self):
        pass

    def make_ticks_rel(self):
        pass

    def __getitem__(self, item):
        if isinstance(item, slice):
            indices = item.indices(len(self))
            return Pattern(
                resolution=self.resolution,
                format=self.format,
                tracks=(super(Pattern, self).__getitem__(i) for i in range(*indices)),
            )
        else:
            return super().__getitem__(item)

    def __getslice__(self, i, j):
        # The deprecated __getslice__ is still called when subclassing
        # built-in types for calls of the form List[i:j]
        return self.__getitem__(slice(i, j))


class Track(list):
    def __init__(self, events=None, tick_relative=True):
        self.tick_relative = tick_relative
        super().__init__(events or [])

    def make_ticks_abs(self):
        pass

    def make_ticks_rel(self):
        pass

    def __getitem__(self, item):
        if isinstance(item, slice):
            indices = item.indices(len(self))
            return Track(super(Track, self).__getitem__(i) for i in range(*indices))
        else:
            return super().__getitem__(item)

    def __getslice__(self, i, j):
        # The deprecated __getslice__ is still called when subclassing
        # built-in types for calls of the form List[i:j]
        return self.__getitem__(slice(i, j))

    def __repr__(self):
        return "Track(\\\n  {})".format(pformat(list(self)).replace("\n", "\n  "))
