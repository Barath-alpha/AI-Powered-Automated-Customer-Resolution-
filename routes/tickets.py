from flask import Blueprint, render_template, request, flash, redirect, url_for, current_app
from flask_login import login_required, current_user
from models import db, Ticket, Attachment, Message
import os
from werkzeug.utils import secure_filename
from datetime import datetime

tickets_bp = Blueprint('tickets', __name__, url_prefix='/tickets')

@tickets_bp.route('/manage')
@login_required
def manage():
    if current_user.role == 'customer':
        return redirect(url_for('customer.dashboard'))
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    return render_template('admin/ticket_management.html', tickets=tickets)
