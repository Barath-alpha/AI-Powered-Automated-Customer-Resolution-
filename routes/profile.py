from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from models import db, User
import json

profile_bp = Blueprint('profile', __name__, url_prefix='/profile')

@profile_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    if request.method == 'POST':
        current_user.name = request.form.get('name')
        current_user.phone = request.form.get('phone')
        current_user.language = request.form.get('language', 'en')
        
        # update preferences
        theme = request.form.get('theme', 'dark')
        email_notifs = request.form.get('email_notifications') == 'on'
        
        prefs = {"theme": theme, "email_notifications": email_notifs}
        current_user.preferences = json.dumps(prefs)
        
        db.session.commit()
        flash('Profile updated successfully.', 'success')
        return redirect(url_for('profile.index'))
        
    prefs = json.loads(current_user.preferences) if current_user.preferences else {}
    return render_template('profile/profile.html', prefs=prefs)
