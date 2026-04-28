import sys
from struct import pack, unpack

from .constants import *
from .containers import *
from .events import *
from .util import *


class ParseError(Exception):
    pass


class ValidationError(Exception):
    pass


def warn_or_error(text, strict=True, is_parse=True):
    pass


class Trackiter:
    def __init__(self, iterable, pos=0):
        self._buf = iterable
        self._it = iter(iterable)
        self._pos = pos

    def __iter__(self):
        return self

    def __next__(self):
        self._pos += 1
        return next(self._it)

    def pos(self):
        pass

    def errmsg(self, msg, data):
        pass

    def assert_data_byte(self, data):
        pass

    def assert_status_byte(self, data):
        pass

    def get_data_byte(self, strict=True):
        pass


class FileReader:
    def read(self, midifile, strict=True):
        pass

    def parse_file_header(self, midifile, strict=True):
        # First four bytes are MIDI header
        pass

    def parse_track_header(self, midifile):
        # First four bytes are Track header
        pass

    def parse_track(self, midifile, track, strict=True):
        pass

    def parse_midi_event(self, trackdata, strict=True):
        # first datum is varlen representing delta-time
        pass


class FileWriter:
    RunningStatus = None

    def __init__(self, file):
        self.file = file

    def write(self, pattern):
        pass

    def write_file_header(self, pattern, length=None):
        pass

    def write_track(self, track):
        pass

    def write_track_header(self, track=None):
        pass

    def encode_track_header(self, trklen):
        pass

    def write_midi_event(self, event):
        # be sure to write the track and pattern headers first
        # can stream to timidity or fluidsynth this way
        pass

    def encode_midi_event(self, event):
        pass


def write_midifile(midifile, pattern):
    pass


def read_midifile(midifile, strict):
    pass
