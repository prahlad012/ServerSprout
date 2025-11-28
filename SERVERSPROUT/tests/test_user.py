import unittest
from src.models.user import User

class TestUserModel(unittest.TestCase):

    def test_user_creation(self):
        user = User("testuser", "password123", "test@example.com", True)
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.is_admin)

    def test_user_repr(self):
        user = User("testuser", "password123")
        self.assertEqual(str(user), "<User testuser>")

if __name__ == "__main__":
    unittest.main()
