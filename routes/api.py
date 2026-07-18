from flask import Blueprint, request, jsonify
from flask_login import current_user, login_required
from models import db, Ticket, Message, KnowledgeBaseArticle

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '').lower()
    
    # Contextual AI Responses
    response_text = "I'm here to help! Could you provide more details about your issue?"
    if 'payment' in message or 'failed' in message or 'billed' in message:
        response_text = "I detected a payment issue. I can automatically create a high-priority ticket for you. Shall I proceed? Reply 'yes' to confirm."
    elif 'password' in message or 'reset' in message or 'login' in message:
        response_text = "You can reset your password by clicking 'Forgot Password' on the login page. Need me to send you the link?"
    elif 'hello' in message or 'hi' in message or 'hey' in message:
        response_text = "Hello! 👋 I'm ResolveAI. I can help with billing, account access, technical issues, and more. What do you need help with?"
    elif 'refund' in message:
        response_text = "I can help initiate a refund request. Our billing team typically processes refunds within 3-5 business days. Would you like me to open a ticket?"
    elif 'slow' in message or 'performance' in message or 'loading' in message:
        response_text = "I'm sorry you're experiencing performance issues! Try clearing your browser cache, or I can escalate this to our technical team."
    elif 'cancel' in message or 'unsubscribe' in message:
        response_text = "I'm sorry to hear you'd like to cancel. Can I help resolve any issues first? If you still want to proceed, I'll connect you with our retention team."
    elif 'invoice' in message or 'receipt' in message:
        response_text = "You can find all invoices under Settings → Billing → Invoice History. Need me to create a ticket for billing support?"
    elif 'agent' in message or 'human' in message or 'person' in message:
        response_text = "I'll connect you with a human agent! Please submit a ticket and our team will respond within 1 hour."
        
    return jsonify({
        'status': 'success',
        'response': response_text,
        'is_ai': True
    })


@api_bp.route('/kb/<int:article_id>/helpful', methods=['POST'])
def kb_helpful(article_id):
    article = KnowledgeBaseArticle.query.get_or_404(article_id)
    article.helpful_votes += 1
    db.session.commit()
    return jsonify({'status': 'success', 'votes': article.helpful_votes})


@api_bp.route('/n8n/webhook', methods=['POST'])
def n8n_webhook():
    # Mock endpoint that n8n would hit
    data = request.get_json(silent=True) or {}
    return jsonify({'status': 'received', 'data': data})

