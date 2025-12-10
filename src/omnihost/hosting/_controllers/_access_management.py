import blacksheep
from dataclasses import dataclass
from blacksheep.server.controllers import Controller
from .._database import Account
from .._database import AccountRepository
from ._identification import Identity
from blacksheep import Response
from blacksheep import FromForm


@dataclass
class RegistrationInfo:
    username: str
    password: str


class AccessManagementController(Controller):
    def __init__(self, account_repo: AccountRepository):
        self._account_repo = account_repo

    @classmethod
    def route(cls):
        return "/access/"

    @blacksheep.post("/register_account")
    async def register_account(self, registration_form: FromForm[RegistrationInfo]) -> Response | None:
        if self._account_repo.has_account_with_username(registration_form.value.username):
            return blacksheep.json({"reason": "username unavailable"}, status=409)
        new_account_id = self._account_repo.get_next_id()
        new_account_username = registration_form.value.username
        new_account_password = registration_form.value.password
        new_account = Account(id=new_account_id, username=new_account_username, password=new_account_password, session_tokens=[])
        self._account_repo.add_new_account(new_account)
        return blacksheep.json({"id": new_account.id})
