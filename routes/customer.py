from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Ticket, Message
from datetime import datetime

customer_bp = Blueprint('customer', __name__, url_prefix='/customer')

@customer_bp.route('/dashboard')
@login_required
def dashboard():
    if current_user.role != 'customer':
        return redirect(url_for('admin.dashboard'))
    tickets = Ticket.query.filter_by(user_id=current_user.id).order_by(Ticket.created_at.desc()).all()
    return render_template('customer/dashboard.html', tickets=tickets)

@customer_bp.route('/ticket/new', methods=['GET', 'POST'])
@login_required
def new_ticket():
    if request.method == 'POST':
        title = request.form.get('subject')
        description = request.form.get('description')
        category = request.form.get('category')
        priority = request.form.get('priority')
        
        # Simple Mock AI Logic for the hackathon
        sentiment = 'Negative' if 'frustrated' in description.lower() or 'angry' in description.lower() else 'Neutral'
        if sentiment == 'Negative': priority = 'High'
        
        ticket = Ticket(
            title=title, 
            description=description, 
            category=category, 
            priority=priority, 
            user_id=current_user.id,
            sentiment=sentiment,
            ai_confidence=0.85
        )
        db.session.add(ticket)
        db.session.commit()
        
        flash('Ticket submitted successfully. Our AI agent is reviewing it.', 'success')
        return redirect(url_for('customer.dashboard'))
        
    return render_template('customer/new_ticket.html')

@customer_bp.route('/ticket/<int:ticket_id>')
@login_required
def view_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    if ticket.user_id != current_user.id:
        flash('Unauthorized access.', 'error')
        return redirect(url_for('customer.dashboard'))
    return render_template('customer/view_ticket.html', ticket=ticket)


@customer_bp.route('/ticket/<int:ticket_id>/reply', methods=['POST'])
@login_required
def reply_ticket(ticket_id):
    ticket = Ticket.query.get_or_404(ticket_id)
    if ticket.user_id != current_user.id:
        flash('Unauthorized access.', 'error')
        return redirect(url_for('customer.dashboard'))
    
    content = request.form.get('content', '').strip()
    if content:
        msg = Message(
            content=content,
            is_ai=False,
            ticket_id=ticket.id,
            user_id=current_user.id
        )
        db.session.add(msg)
        
        # Auto AI response logic
        lower = content.lower()
        ai_reply = None
        if any(w in lower for w in ['thank', 'thanks', 'solved', 'resolved', 'fixed']):
            ai_reply = "You're welcome! I'm glad we could help. Feel free to reach out anytime. 😊"
        elif any(w in lower for w in ['urgent', 'asap', 'critical', 'emergency']):
            ai_reply = "I've noted the urgency of your request and escalated it to our senior team immediately."
        elif any(w in lower for w in ['refund', 'money', 'charge', 'billed']):
            ai_reply = "Our billing team will review your case and respond within 1 business day."
        
        if ai_reply:
            ai_msg = Message(
                content=ai_reply,
                is_ai=True,
                ticket_id=ticket.id,
                user_id=None
            )
            db.session.add(ai_msg)
        
        db.session.commit()
        flash('Your reply has been sent.', 'success')
    
    return redirect(url_for('customer.view_ticket', ticket_id=ticket_id))

