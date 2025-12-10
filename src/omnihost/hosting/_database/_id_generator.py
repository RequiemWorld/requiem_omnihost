from itertools import count


class IDGenerator:
    def __init__(self):
        self._id_counter = count(start=1)

    def next_id(self) -> int:
        return next(self._id_counter)