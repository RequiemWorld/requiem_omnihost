from . import OmniHostTestCase


class TestCreatingServer(OmniHostTestCase):
    def setUp(self):
        super().setUp()

    def test_should_create_server_with_name_given(self):
        server_info = self._server_management.create_server("My Server Name")
        self.assertEqual("My Server Name", server_info.name)

    def test_should_create_first_server_with_id_of_1(self):
        server_info = self._server_management.create_server("My Server Name")
        self.assertEqual(1, server_info.id)

    def test_should_create_servers_with_id_incrementing_by_one_each_time(self):
        self.assertEqual(1, self._server_management.create_server("A Server").id)
        self.assertEqual(2, self._server_management.create_server("B Server").id)
        self.assertEqual(3, self._server_management.create_server("C Server").id)

