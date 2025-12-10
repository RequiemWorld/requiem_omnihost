from blacksheep import Request
from guardpost import Identity
from guardpost import AuthenticationHandler
from ..._database import Account
from ..._database import AccountRepository


class OmniHostUser(Identity):
    @property
    def id(self) -> str | None:
        return self.get("id")


class OmniHostAuthHandler(AuthenticationHandler):
    def __init__(self, account_repo: AccountRepository):
        self._account_repo = account_repo

    async def authenticate(self, context: Request) -> Identity | None:
        session_token = context.get_first_header(b"Authorization")
        if session_token:
            matching_account = self._account_repo.find_by_session_token(session_token.decode())
            context.identity = Identity({"id": matching_account.id}, "real")
        else:
            context.identity = None
        return context.identity