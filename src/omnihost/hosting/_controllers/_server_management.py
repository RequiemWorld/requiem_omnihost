import blacksheep
from blacksheep.server.controllers import Controller
from .._database import Server
from .._database import ServerRepository


class ServerManagementController(Controller):
    def __init__(self, server_repo: ServerRepository):
        self._server_repo = server_repo

    @classmethod
    def route(cls):
        return "/servers/"

    @blacksheep.post("/create")
    async def create(self, request: blacksheep.Request) -> dict:
        form_data =  await request.form()
        new_server_name = form_data.get("name")
        new_server_id = self._server_repo.get_next_id()
        new_server = Server(id=new_server_id, name=new_server_name)
        return {"server": {"id": new_server.id, "name": new_server.name}}