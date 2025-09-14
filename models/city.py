#!/usr/bin/python3
"""
This module defines the City class which inherits from BaseModel.
"""
from models.base_model import BaseModel


class City(BaseModel):
    """
    Defines a City with various attributes.
    
    Attributes:
        state_id (str): The ID of the state the city belongs to.
        name (str): The name of the city.
    """
    state_id = ""
    name = ""
    
    def __init__(self, *args, **kwargs):
        """Initializes a new City instance."""
        super().__init__(*args, **kwargs)
