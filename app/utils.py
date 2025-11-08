"""
Utility functions for Landing Page Generator
"""
import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app
from PIL import Image


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


def save_upload_file(file, user_id):
    """
    Save uploaded file and return file info

    Args:
        file: FileStorage object
        user_id: ID of the user uploading the file

    Returns:
        dict: File information (filename, file_path, etc.)
    """
    if not file or not allowed_file(file.filename):
        return None

    # Generate unique filename
    original_filename = secure_filename(file.filename)
    ext = original_filename.rsplit('.', 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"

    # Create user directory
    user_upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], str(user_id))
    os.makedirs(user_upload_dir, exist_ok=True)

    # Save file
    file_path = os.path.join(user_upload_dir, filename)
    file.save(file_path)

    # Get image dimensions if it's an image
    width, height = None, None
    try:
        with Image.open(file_path) as img:
            width, height = img.size
    except:
        pass

    # Get file size
    file_size = os.path.getsize(file_path)

    return {
        'filename': filename,
        'original_filename': original_filename,
        'file_path': file_path,
        'file_size': file_size,
        'width': width,
        'height': height,
        'mime_type': file.content_type
    }


def delete_file(file_path):
    """Delete a file"""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
    except Exception as e:
        current_app.logger.error(f"Error deleting file {file_path}: {str(e)}")
    return False


def get_file_url(file_path):
    """Convert file path to URL"""
    if not file_path:
        return None

    # Remove the upload folder prefix
    upload_folder = current_app.config['UPLOAD_FOLDER']
    if file_path.startswith(upload_folder):
        relative_path = file_path[len(upload_folder):].lstrip('/')
        return f"/uploads/{relative_path}"

    return file_path


def translate_text(text, target_language, source_language='en'):
    """
    Translate text to target language

    Args:
        text: Text to translate
        target_language: Target language code
        source_language: Source language code

    Returns:
        str: Translated text
    """
    # Skip if same language
    if target_language == source_language:
        return text

    try:
        from googletrans import Translator
        translator = Translator()
        result = translator.translate(text, src=source_language, dest=target_language)
        return result.text
    except Exception as e:
        current_app.logger.error(f"Translation error: {str(e)}")
        return text  # Return original text on error


def get_translation(content_type, content_id, field_name, language):
    """
    Get translation for a specific content field

    Args:
        content_type: Type of content (page, section, form, field)
        content_id: ID of the content
        field_name: Name of the field to translate
        language: Target language

    Returns:
        str or None: Translated text or None if not found
    """
    from models import Translation

    translation = Translation.query.filter_by(
        content_type=content_type,
        content_id=content_id,
        field_name=field_name,
        language=language
    ).first()

    return translation.translated_text if translation else None


def save_translation(content_type, content_id, field_name, language, text, is_auto=False):
    """
    Save translation for a content field

    Args:
        content_type: Type of content
        content_id: ID of the content
        field_name: Name of the field
        language: Target language
        text: Translated text
        is_auto: Whether this is auto-translated
    """
    from models import Translation, db

    translation = Translation.query.filter_by(
        content_type=content_type,
        content_id=content_id,
        field_name=field_name,
        language=language
    ).first()

    if translation:
        translation.translated_text = text
        translation.is_auto_translated = is_auto
    else:
        translation = Translation(
            content_type=content_type,
            content_id=content_id,
            field_name=field_name,
            language=language,
            translated_text=text,
            is_auto_translated=is_auto
        )
        db.session.add(translation)

    db.session.commit()


def auto_translate_content(content_type, content_id, fields, source_language='en'):
    """
    Auto-translate content fields to all supported languages

    Args:
        content_type: Type of content
        content_id: ID of the content
        fields: Dict of field_name: text pairs to translate
        source_language: Source language
    """
    from flask import current_app

    supported_languages = current_app.config['SUPPORTED_LANGUAGES']

    for language in supported_languages:
        if language == source_language:
            continue

        for field_name, text in fields.items():
            if text:
                translated = translate_text(text, language, source_language)
                save_translation(content_type, content_id, field_name, language, translated, is_auto=True)


def paginate(query, page, per_page):
    """
    Paginate a query

    Args:
        query: SQLAlchemy query
        page: Page number
        per_page: Items per page

    Returns:
        tuple: (items, total, has_prev, has_next)
    """
    total = query.count()
    items = query.offset((page - 1) * per_page).limit(per_page).all()
    has_prev = page > 1
    has_next = (page * per_page) < total

    return items, total, has_prev, has_next


def get_user_from_session():
    """
    Get user from session (placeholder - integrate with your auth system)

    Returns:
        User object or None
    """
    # TODO: Integrate with your existing authentication system
    # This should check the session and return the logged-in user
    # For now, we'll use a simple approach
    from flask import session

    if 'user_id' in session:
        # Import here to avoid circular imports
        from sqlalchemy import text
        from models import db

        result = db.session.execute(
            text("SELECT id, username, email FROM accounts_customuser WHERE id = :user_id"),
            {'user_id': session['user_id']}
        )
        user = result.fetchone()
        return user

    return None


def require_login(f):
    """Decorator to require login"""
    from functools import wraps
    from flask import redirect, url_for, flash

    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_user_from_session()
        if not user:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function
