import os
import rodi
import uvicorn
import importlib
import blacksheep
from typing import Type
from blacksheep.server.controllers import Controller
from ._database import ServerRepository, AccountRepository
from ._controllers import OmniHostAuthHandler


def _controller_import_helper(controllers_package_import_name: str) -> list[Type]:
    """
    A solution to use the controllers directory in a relative directory in a package,
    also returns every single controller subclass regardless of them being in these imports.
    """
    package_thing = importlib.import_module(controllers_package_import_name, __name__)
    module_names_in_package = []
    for module_file_name in os.listdir(os.path.dirname(package_thing.__file__)):
        if module_file_name == ".py":
            module_names_in_package.append(module_names_in_package)
        module_names_in_package.append(module_file_name.removesuffix(".py"))
    importable_module_names = []
    for module_name in module_names_in_package:
        importable_module_name = controllers_package_import_name + "." + module_name
        importable_module_names.append(importable_module_name)
    for importable_module_name in importable_module_names:
        importlib.import_module(importable_module_name, __name__)
    return Controller.__subclasses__()

def run_server(host: str, port: int) -> None:
    application = blacksheep.Application()

    application.use_controllers()
    # TODO Decide if this should fork to not mess with import state
    application.register_controllers(_controller_import_helper("._controllers"))
    container: rodi.Container = application.services
    container.add_singleton(AccountRepository, AccountRepository)
    container.add_singleton(ServerRepository, ServerRepository)

    # Authentication handler has to be in the dependency injection container for everything to work
    container.add_singleton(OmniHostAuthHandler, OmniHostAuthHandler)
    authentication_strategy = application.use_authentication()
    authentication_strategy.add(OmniHostAuthHandler)
    uvicorn.run(application, host=host, port=port)