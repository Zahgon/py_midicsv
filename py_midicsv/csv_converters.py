### System ###
import struct

### Local ###
from .midi.events import *


def as_midi_bytes(text):
    pass


def to_NoteOffEvent(track, time, identifier, line):
    pass


def to_NoteOnEvent(track, time, identifier, line):
    pass


def to_AfterTouchEvent(track, time, identifier, line):
    pass


def to_ControlChangeEvent(track, time, identifier, line):
    pass


def to_ProgramChangeEvent(track, time, identifier, line):
    pass


def to_ChannelAfterTouchEvent(track, time, identifier, line):
    pass


def to_PitchWheelEvent(track, time, identifier, line):
    pass


def to_SequenceNumberMetaEvent(track, time, identifier, line):
    pass


def to_ProgramNameEvent(track, time, identifier, line):
    pass


def to_TextMetaEvent(track, time, identifier, line):
    pass


def to_CopyrightMetaEvent(track, time, identifier, line):
    pass


def to_TrackNameEvent(track, time, identifier, line):
    pass


def to_InstrumentNameEvent(track, time, identifier, line):
    pass


def to_LyricsEvent(track, time, identifier, line):
    pass


def to_MarkerEvent(track, time, identifier, line):
    pass


def to_CuePointEvent(track, time, identifier, line):
    pass


def to_ChannelPrefixEvent(track, time, identifier, line):
    pass


def to_PortEvent(track, time, identifier, line):
    pass


def to_EndOfTrackEvent(track, time, identifier, line):
    pass


def to_DeviceNameEvent(track, time, identifier, line):
    pass


def to_TrackLoopEvent(track, time, identifier, line):
    pass


def to_SetTempoEvent(track, time, identifier, line):
    pass


def to_SmpteOffsetEvent(track, time, identifier, line):
    pass


def to_TimeSignatureEvent(track, time, identifier, line):
    pass


def to_KeySignatureEvent(track, time, identifier, line):
    pass


def hx(s):
    pass


def to_SequencerSpecificEvent(track, time, identifier, line):
    pass


def to_SysexEvent(track, time, identifier, line):
    pass


def to_SysexF7Event(track, time, identifier, line):
    pass
