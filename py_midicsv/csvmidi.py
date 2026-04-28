### System ###
import csv

from .events import csv_to_midi_map
from .midi.containers import *

### Local ###
from .midi.events import *

COMMENT_DELIMITERS = ("#", ";")


def parse(file, strict=True):
    """Parses a CSV file into MIDI format.

    Args:
        file: A string giving the path to a file on disk or
              an open file-like object.

    Returns:
        A Pattern() object containing the byte-representations as parsed from
        the input file.
    """
    pass
