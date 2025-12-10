import httpx
from dataclasses import dataclass
from .errors import RegistrationError
from .errors import UsernameTakenError


@dataclass
class ServerInfo:
    id: int
    name: str

    @staticmethod
    def from_server_info_dict(server_info: dict) -> "ServerInfo":
        return ServerInfo(id=server_info["id"], name=server_info["name"])


class OmniHostServerManagementDriver:
    def __init__(self, api_base_url: str):
        self._client = httpx.Client(base_url=api_base_url)

    def create_server(self, name: str) -> ServerInfo:
        response = self._client.post("/servers/create", data={"name": name})
        # modeled in the same style as digitalocean, see how it has the "droplet" dictionary within for theirs:
        # https://github.com/RequiemWorld/requiem_experiments/blob/main/deployment_experiments/homebrew/shared_packages/betterdo/__init__.py#L110
        return ServerInfo.from_server_info_dict(response.json()["server"])


class OmniHostAccessManagementDriver:
    def __init__(self, api_base_url: str):
        self._client = httpx.Client(base_url=api_base_url)

    def register_account(self, username: str, password: str) -> int:
        """
        :raises UsernameTakenError: When the username isn't available.
        :returns: The identifier of the registered account.
        """
        response = self._client.post("/access/register_account", data={"username": username, "password": password})
        if not response.is_success:
            reason = response.json()["reason"]
            if "username unavailable" in reason:
                raise UsernameTakenError(f"the username {username} was taken")
        return response.json()["id"]
