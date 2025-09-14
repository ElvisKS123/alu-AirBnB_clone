#!/usr/bin/python3
"""
This module defines the Review class which inherits from BaseModel.
"""
from models.base_model import BaseModel


class Review(BaseModel):
    """
    Defines a Review with various attributes.
    
    Attributes:
        place_id (str): The ID of the place being reviewed.
        user_id (str): The ID of the user who wrote the review.
        text (str): The content of the review.
    """
    place_id = ""
    user_id = ""
    text = ""
    
    def __init__(self, *args, **kwargs):
        """Initializes a new Review instance."""
        super().__init__(*args, **kwargs)
