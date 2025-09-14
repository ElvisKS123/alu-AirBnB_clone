#!/usr/bin/python3
"""
This module defines the Amenity class which inherits from BaseModel.
"""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """
    Defines an Amenity with various attributes.
    
    Attributes:
        name (str): The name of the amenity.
    """
    name = ""
    
    def __init__(self, *args, **kwargs):
        """Initializes a new Amenity instance."""
        super().__init__(*args, **kwargs)
