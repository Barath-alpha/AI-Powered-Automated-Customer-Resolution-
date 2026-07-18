from flask import Blueprint, render_template, request
from models import db, KnowledgeBaseArticle

kb_bp = Blueprint('kb', __name__, url_prefix='/kb')

@kb_bp.route('/')
def index():
    query = request.args.get('q', '')
    if query:
        articles = KnowledgeBaseArticle.query.filter(KnowledgeBaseArticle.title.ilike(f'%{query}%') | KnowledgeBaseArticle.content.ilike(f'%{query}%')).all()
    else:
        articles = KnowledgeBaseArticle.query.limit(10).all()
    return render_template('kb/kb.html', articles=articles, query=query)

@kb_bp.route('/article/<int:article_id>')
def view_article(article_id):
    article = KnowledgeBaseArticle.query.get_or_404(article_id)
    article.views += 1
    db.session.commit()
    return render_template('kb/article.html', article=article)
