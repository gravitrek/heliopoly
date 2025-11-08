"""
API Blueprint - RESTful API for form submissions and data
"""
from flask import Blueprint

api = Blueprint('api', __name__)

from . import routes
