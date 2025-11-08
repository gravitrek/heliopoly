"""
Forms Blueprint - Form management
"""
from flask import Blueprint

forms = Blueprint('forms', __name__)

from . import routes
