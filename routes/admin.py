from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import db, Ticket, User, Message

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role not in ['admin', 'agent']:
        return redirect(url_for('customer.dashboard'))
        
    total_tickets = Ticket.query.count()
    open_tickets = Ticket.query.filter_by(status='Open').count()
    pending_tickets = Ticket.query.filter_by(status='Pending').count()
    resolved_tickets = Ticket.query.filter_by(status='Resolved').count()
    users_count = User.query.count()
    
    # Avg AI confidence across all tickets
    from sqlalchemy import func
    avg_confidence = db.session.query(func.avg(Ticket.ai_confidence)).scalar() or 0.0

    stats = {
        'total': total_tickets,
        'open': open_tickets,
        'pending': pending_tickets,
        'resolved': resolved_tickets,
        'users': users_count,
        'avg_confidence': round(avg_confidence * 100, 1)
    }
    
    recent_tickets = Ticket.query.order_by(Ticket.created_at.desc()).limit(10).all()
    
    return render_template('admin/dashboard.html', stats=stats, tickets=recent_tickets)


@admin_bp.route('/ticket/<int:ticket_id>')
@login_required
def ticket_detail(ticket_id):
    if current_user.role not in ['admin', 'agent']:
        return redirect(url_for('customer.dashboard'))
    ticket = Ticket.query.get_or_404(ticket_id)
    return render_template('admin/ticket_detail.html', ticket=ticket)


@admin_bp.route('/ticket/<int:ticket_id>/reply', methods=['POST'])
@login_required
def send_reply(ticket_id):
    if current_user.role not in ['admin', 'agent']:
        return redirect(url_for('customer.dashboard'))
    ticket = Ticket.query.get_or_404(ticket_id)
    content = request.form.get('content', '').strip()
    is_ai = request.form.get('is_ai') == 'on'
    
    if content:
        msg = Message(  # type: ignore[call-arg]
            content=content,
            is_ai=is_ai,
            ticket_id=ticket.id,
            user_id=None if is_ai else current_user.id
        )
        db.session.add(msg)
        db.session.commit()
        flash('Reply sent successfully.', 'success')
    return redirect(url_for('admin.ticket_detail', ticket_id=ticket_id))


@admin_bp.route('/ticket/<int:ticket_id>/status', methods=['POST'])
@login_required
def update_ticket_status(ticket_id):
    """JSON endpoint for inline status updates from ticket management table."""
    if current_user.role not in ['admin', 'agent']:
        return jsonify({'status': 'error', 'message': 'Unauthorized'}), 403
    ticket = Ticket.query.get_or_404(ticket_id)
    data = request.get_json()
    new_status = data.get('status')
    valid_statuses = ['Open', 'Pending', 'Resolved', 'Closed']
    if new_status not in valid_statuses:
        return jsonify({'status': 'error', 'message': 'Invalid status'}), 400
    ticket.status = new_status
    db.session.commit()
    return jsonify({'status': 'success', 'new_status': new_status})


@admin_bp.route('/ticket/<int:ticket_id>/status/update', methods=['POST'])
@login_required
def update_ticket_status_form(ticket_id):
    """Form POST endpoint for status update from ticket detail page."""
    if current_user.role not in ['admin', 'agent']:
        return redirect(url_for('customer.dashboard'))
    ticket = Ticket.query.get_or_404(ticket_id)
    new_status = request.form.get('status')
    valid_statuses = ['Open', 'Pending', 'Resolved', 'Closed']
    if new_status in valid_statuses:
        ticket.status = new_status
        db.session.commit()
        flash(f'Ticket status updated to {new_status}.', 'success')
    return redirect(url_for('admin.ticket_detail', ticket_id=ticket_id))
