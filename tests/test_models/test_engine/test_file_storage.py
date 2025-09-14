#!/usr/bin/python3
"""
Unit tests for the FileStorage class.
"""
import unittest
import os
import json
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel
from models.user import User


class TestFileStorage(unittest.TestCase):
    """Test cases for the FileStorage class."""

    def setUp(self):
        """Set up test fixtures."""
        self.storage = FileStorage()
        self.storage._FileStorage__objects = {}
        self.base = BaseModel()
        self.user = User()
        self.storage.new(self.base)
        self.storage.new(self.user)

    def tearDown(self):
        """Clean up after tests."""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass

    def test_all_method(self):
        """Test that all returns the __objects dictionary."""
        objects = self.storage.all()
        self.assertIsInstance(objects, dict)
        # Check that our test objects are in the storage
        self.assertIn(f"BaseModel.{self.base.id}", objects)
        self.assertIn(f"User.{self.user.id}", objects)

    def test_new_method(self):
        """Test that new adds an object to __objects."""
        new_base = BaseModel()
        self.storage.new(new_base)
        key = f"{new_base.__class__.__name__}.{new_base.id}"
        self.assertIn(key, self.storage.all())

    def test_save_method(self):
        """Test that save properly saves objects to file.json."""
        self.storage.save()
        self.assertTrue(os.path.exists("file.json"))
        with open("file.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertIn(f"BaseModel.{self.base.id}", data)
        self.assertIn(f"User.{self.user.id}", data)

    def test_reload_method(self):
        """Test that reload properly loads objects from file.json."""
        self.storage.save()
        self.storage._FileStorage__objects = {}
        self.storage.reload()
        objects = self.storage.all()
        self.assertIn(f"BaseModel.{self.base.id}", objects)
        self.assertIn(f"User.{self.user.id}", objects)

    def test_reload_nonexistent_file(self):
        """Test that reload doesn't fail if file.json doesn't exist."""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass
        try:
            self.storage.reload()
        except Exception as e:
            self.fail(f"reload() raised {type(e).__name__} unexpectedly!")

    def test_save_reload_objects(self):
        """Test that objects are properly saved and reloaded."""
        # Save objects to file
        self.storage.save()
        
        # Create new storage and reload
        new_storage = FileStorage()
        new_storage.reload()
        
        # Get all objects from both storages
        original_objects = self.storage.all()
        new_objects = new_storage.all()
        
        # Check that the same objects exist in both
        for key in original_objects:
            self.assertIn(key, new_objects)
            self.assertEqual(original_objects[key].to_dict(), 
                           new_objects[key].to_dict())


if __name__ == '__main__':
    unittest.main()
