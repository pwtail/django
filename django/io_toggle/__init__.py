
from .toggle import fetch
from .exceptions import FetchBlocked


def check_io_toggle():
    if not fetch.enabled:
        raise FetchBlocked
