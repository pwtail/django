import threading
from contextlib import ContextDecorator


class FetchToggle(ContextDecorator):

    def __init__(self):
        self._toggle = threading.local()
        self._toggle.enabled = False

    @property
    def enabled(self):
        return self._toggle.enabled

    def __enter__(self):
        self._toggle.enabled = True

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._toggle.enabled = False

    def __or__(self, other):
        with self:
            other.__fetch_me__()
            return other

    __ror__ = __or__


fetch = FetchToggle()
