from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to continue.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session or not session.get('is_admin'):
            flash('Admin access required.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated

def guest_only(f):
    """Redirect logged-in users away from auth pages."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' in session:
            return redirect(url_for('dashboard.index'))
        return f(*args, **kwargs)
    return decorated
