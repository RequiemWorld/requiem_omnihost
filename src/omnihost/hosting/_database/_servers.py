from dataclasses import dataclass
from ._id_generator import IDGenerator


@dataclass
class Server:
    id: int
    name: str


class ServerRepository:
    def __init__(self):
        self._servers = []
        self._id_generator = IDGenerator()

    def add_new_server(self, server: Server) -> None:
        self._servers.append(server)

    def get_next_id(self) -> int:
        return self._id_generator.next_id()