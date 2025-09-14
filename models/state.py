#!/usr/bin/python3
"""
This module defines the State class which inherits from BaseModel.
"""
from models.base_model import BaseModel


class State(BaseModel):
    """
    Defines a State with various attributes.
    
    Attributes:
        name (str): The name of the state.
    """
    name = ""
    
    def __init__(self, *args, **kwargs):
        """Initializes a new State instance."""
        super().__init__(*args, **kwargs)
