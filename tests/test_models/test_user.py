#!/usr/bin/python3
"""
Unit tests for the User class.
"""
import unittest
from models.user import User
from models.base_model import BaseModel


class TestUser(unittest.TestCase):
    """Test cases for the User class."""

    def setUp(self):
        """Set up test fixtures."""
        self.user = User()
        self.user.email = "test@example.com"
        self.user.password = "password123"
        self.user.first_name = "John"
        self.user.last_name = "Doe"

    def test_instance_creation(self):
        """Test that a User instance is properly created."""
        self.assertIsInstance(self.user, User)
        self.assertIsInstance(self.user, BaseModel)
        self.assertTrue(hasattr(self.user, 'email'))
        self.assertTrue(hasattr(self.user, 'password'))
        self.assertTrue(hasattr(self.user, 'first_name'))
        self.assertTrue(hasattr(self.user, 'last_name'))
        self.assertEqual(self.user.email, "test@example.com")
        self.assertEqual(self.user.password, "password123")
        self.assertEqual(self.user.first_name, "John")
        self.assertEqual(self.user.last_name, "Doe")

    def test_default_values(self):
        """Test that default values are set correctly."""
        new_user = User()
        self.assertEqual(new_user.email, "")
        self.assertEqual(new_user.password, "")
        self.assertEqual(new_user.first_name, "")
        self.assertEqual(new_user.last_name, "")

    def test_to_dict_method(self):
        """Test the to_dict method includes User attributes."""
        user_dict = self.user.to_dict()
        self.assertEqual(user_dict['__class__'], 'User')
        self.assertEqual(user_dict['email'], 'test@example.com')
        self.assertEqual(user_dict['password'], 'password123')
        self.assertEqual(user_dict['first_name'], 'John')
        self.assertEqual(user_dict['last_name'], 'Doe')
        self.assertIn('id', user_dict)
        self.assertIn('created_at', user_dict)
        self.assertIn('updated_at', user_dict)

    def test_create_instance_from_dict(self):
        """Test creating a User instance from a dictionary."""
        user_dict = self.user.to_dict()
        new_user = User(**user_dict)
        self.assertEqual(self.user.id, new_user.id)
        self.assertEqual(self.user.email, new_user.email)
        self.assertEqual(self.user.password, new_user.password)
        self.assertEqual(self.user.first_name, new_user.first_name)
        self.assertEqual(self.user.last_name, new_user.last_name)


if __name__ == '__main__':
    unittest.main()
