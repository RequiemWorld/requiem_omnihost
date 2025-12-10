import signal
import logging
import random
import sys
import unittest
from subprocess import Popen
from omnihost.testing import OmniHostAccessManagementDriver
from omnihost.testing import OmniHostServerManagementDriver
from requiem_testing import wait_for_tcp4_port_connectivity


class OmniHostTestCase(unittest.TestCase):

    def setUp(self):
        # Make sure to mark tests/ as tests sources root in pycharm
        logging.basicConfig(level=logging.DEBUG)
        host = "127.8.8.8"
        random_port = random.randint(30000, 40000)
        api_base_url = f"http://{host}:{random_port}/"
        self._access = OmniHostAccessManagementDriver(api_base_url)
        self._server_management = OmniHostServerManagementDriver(api_base_url)
        omnihost_path_command = [sys.executable, "../src/omnihost"]
        self._server_process = Popen(omnihost_path_command + ["--host", host, "--port", str(random_port)])
        wait_for_tcp4_port_connectivity(host, random_port, 5)

    def tearDown(self):
        self._server_process.send_signal(signal.SIGKILL)