import secrets
from dataclasses import dataclass
from omnihost.hosting._database._id_generator import IDGenerator


@dataclass
class Account:
    id: int
    username: str
    password: str  # this isn't a serious host, and nothing sensitive should ever be put here.
    session_tokens: list[str]


class AccountRepository:
    def __init__(self):
        self._accounts = list()
        self._id_generator = IDGenerator()

    def add_new_account(self, account: Account):
        self._accounts.append(account)

    def get_next_id(self):
        return self._id_generator.next_id()

    def make_session_token(self) -> str:
        return secrets.token_hex(16)  # securely random 32 characters

    def has_account_with_username(self, username: str) -> bool:
        for account in self._accounts:
            if account.username == username:
                return True
        return False

    def find_by_session_token(self, session_token: str) -> Account | None:
        for account in self._accounts:
            if session_token in account.session_tokens:
                return account
        return None

    def find_by_username_and_password(self, username: str, password: str) -> Account | None:
        for account in self._accounts:
            has_matching_username = account.username == username
            has_matching_password = account.password == password
            if has_matching_username and has_matching_password:
                return account
        return None