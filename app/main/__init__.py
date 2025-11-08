"""
Main Blueprint - Public pages and landing page viewing
"""
from flask import Blueprint

main = Blueprint('main', __name__)

from . import routes
