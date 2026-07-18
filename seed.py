import os
from app import create_app
from models import db, User, Ticket, Message
from werkzeug.security import generate_password_hash

app = create_app()

def seed_database():
    with app.app_context():
        # Drop all and recreate
        db.drop_all()
        db.create_all()

        # Create Admin
        admin = User(
            name='System Administrator',
            email='admin@resolveai.com',
            password=generate_password_hash('admin123', method='pbkdf2:sha256'),
            role='admin'
        )
        
        # Create Customer
        customer = User(
            name='John Doe',
            email='customer@example.com',
            password=generate_password_hash('password123', method='pbkdf2:sha256'),
            role='customer'
        )
        
        db.session.add(admin)
        db.session.add(customer)
        db.session.commit()

        # Create Tickets
        ticket1 = Ticket(
            title='Unable to access billing portal',
            description='I keep getting a 403 error when trying to download my invoice for the last month. This is very frustrating as I need it for taxes.',
            status='Open',
            priority='High',
            category='Billing',
            sentiment='Negative',
            ai_confidence=0.92,
            user_id=customer.id
        )
        
        ticket2 = Ticket(
            title='How to invite team members?',
            description='I just upgraded my plan but cannot find the button to invite my colleagues.',
            status='Resolved',
            priority='Low',
            category='Account',
            sentiment='Neutral',
            ai_confidence=0.88,
            user_id=customer.id
        )

        db.session.add(ticket1)
        db.session.add(ticket2)
        db.session.commit()

        # Create Messages
        msg1 = Message(
            content='Hello John, our AI agent has automatically routed your ticket to the priority queue. A human agent is reviewing your billing portal access right now.',
            is_ai=True,
            ticket_id=ticket1.id
        )
        
        msg2 = Message(
            content='To invite team members, go to Settings -> Team -> Invite User. This requires the Admin role.',
            is_ai=True,
            ticket_id=ticket2.id
        )
        
        db.session.add(msg1)
        db.session.add(msg2)
        db.session.commit()

        # Create Knowledge Base Articles
        from models import KnowledgeBaseArticle
        kb_articles = [
            KnowledgeBaseArticle(
                title='How to reset your password',
                content="""<h2>Resetting Your Password</h2>
<p>If you've forgotten your password, follow these steps to regain access to your account:</p>
<ol>
<li>Go to the <strong>Login page</strong> and click <strong>"Forgot your password?"</strong></li>
<li>Enter your registered email address.</li>
<li>Check your inbox for a password reset email (check spam too!).</li>
<li>Click the secure link in the email.</li>
<li>Enter and confirm your new password.</li>
<li>Sign in with your new credentials.</li>
</ol>
<p><strong>Note:</strong> Password reset links expire after 1 hour for security reasons.</p>""",
                category='Account',
                views=142,
                helpful_votes=89
            ),
            KnowledgeBaseArticle(
                title='How to download your invoice',
                content="""<h2>Downloading Invoices</h2>
<p>You can access all your past invoices directly from your account settings:</p>
<ol>
<li>Log in to your ResolveAI account.</li>
<li>Navigate to <strong>Settings → Billing</strong>.</li>
<li>Click on <strong>Invoice History</strong>.</li>
<li>Find the invoice you need and click the <strong>Download PDF</strong> button.</li>
</ol>
<p>If you are unable to access the billing portal, please open a support ticket and our team will assist you.</p>""",
                category='Billing',
                views=310,
                helpful_votes=201
            ),
            KnowledgeBaseArticle(
                title='How to invite team members',
                content="""<h2>Inviting Team Members</h2>
<p>Collaboration is easy with ResolveAI. Here's how to bring your team on board:</p>
<ol>
<li>Go to <strong>Settings → Team</strong>.</li>
<li>Click <strong>Invite User</strong> in the top right.</li>
<li>Enter your teammate's email address and select their role.</li>
<li>Click <strong>Send Invitation</strong>.</li>
</ol>
<p>Invited users will receive an email to set up their account. The invitation expires after 7 days.</p>
<p><strong>Note:</strong> Only Admin role users can invite new team members.</p>""",
                category='Account',
                views=88,
                helpful_votes=55
            ),
            KnowledgeBaseArticle(
                title='Understanding AI Sentiment Analysis',
                content="""<h2>How Our AI Sentiment Analysis Works</h2>
<p>ResolveAI uses advanced natural language processing to understand customer emotions and prioritize tickets accordingly.</p>
<h3>Sentiment Categories</h3>
<ul>
<li><strong>Positive</strong> – Customer is satisfied or expressing praise.</li>
<li><strong>Neutral</strong> – Standard inquiry or information request.</li>
<li><strong>Negative</strong> – Customer is frustrated or expressing urgency.</li>
</ul>
<h3>Auto-Escalation</h3>
<p>When negative sentiment is detected with high confidence (>80%), tickets are automatically escalated to senior agents and marked as High Priority.</p>
<p>This ensures urgent customer issues are never missed.</p>""",
                category='Technical',
                views=215,
                helpful_votes=178
            ),
            KnowledgeBaseArticle(
                title='Requesting a refund',
                content="""<h2>Refund Policy & Process</h2>
<p>We offer refunds under the following conditions:</p>
<ul>
<li>Request made within <strong>30 days</strong> of purchase.</li>
<li>Service was not used excessively (fair use policy applies).</li>
<li>Account is in good standing.</li>
</ul>
<h3>How to Request a Refund</h3>
<ol>
<li>Open a support ticket with the subject: <strong>"Refund Request – [Order ID]"</strong></li>
<li>Include your reason for the refund request.</li>
<li>Our billing team will review and respond within 1-3 business days.</li>
</ol>
<p>Approved refunds are processed back to the original payment method within 5-10 business days.</p>""",
                category='Billing',
                views=420,
                helpful_votes=312
            ),
            KnowledgeBaseArticle(
                title='Troubleshooting slow page loads',
                content="""<h2>Fixing Performance Issues</h2>
<p>If ResolveAI is loading slowly for you, try these steps in order:</p>
<h3>Quick Fixes</h3>
<ol>
<li><strong>Clear your browser cache</strong> (Ctrl+Shift+Delete or Cmd+Shift+Delete).</li>
<li><strong>Try a different browser</strong> (Chrome, Firefox, Edge).</li>
<li><strong>Disable browser extensions</strong> that might interfere.</li>
<li><strong>Check your internet connection</strong> speed.</li>
</ol>
<h3>Still Slow?</h3>
<p>If the above doesn't help, check our <a href="#" class="text-indigo-400">Status Page</a> for any ongoing incidents. If there are none, please open a technical support ticket with:</p>
<ul>
<li>Your browser and version</li>
<li>Operating system</li>
<li>Screenshot of the slow behavior</li>
</ul>""",
                category='Technical',
                views=167,
                helpful_votes=123
            ),
        ]
        
        for article in kb_articles:
            db.session.add(article)
        db.session.commit()

        print("Database seeded successfully!")
        print("Admin login: admin@resolveai.com / admin123")
        print("Customer login: customer@example.com / password123")
        print(f"Created {len(kb_articles)} KB articles.")


if __name__ == '__main__':
    seed_database()
