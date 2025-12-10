from . import OmniHostTestCase
from omnihost.testing.errors import UsernameTakenError


class TestRegistration(OmniHostTestCase):

    def test_should_be_given_id_of_account_after_registration(self):
        first_registered_account_id = 1
        self.assertEqual(first_registered_account_id, self._access.register_account("SomeName", "SomePassword"))


class TestRegistrationErrors(OmniHostTestCase):

    def test_should_error_when_account_with_username_already_registered(self):
        self._access.register_account("MyName123", "password1")
        with self.assertRaises(UsernameTakenError):
            self._access.register_account("MyName123", "password2")
