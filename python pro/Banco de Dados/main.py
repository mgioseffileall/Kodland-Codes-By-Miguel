from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# Tarefa #1
class Card(db.Model):
    # Colunas da tabela
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(300), nullable=False)
    text = db.Column(db.Text, nullable=False)

    # Como o objeto aparece quando é impresso
    def __repr__(self):
        return f'<Card {self.id}>'


# Página inicial: mostra todos os cards salvos
@app.route('/')
def index():
    # Tarefa #2. Exibindo os objetos do DB em index.html
    cards =Card.query.order_by(Card.id).all()
    return render_template('index.html', cards=cards)


# Página de um card específico
@app.route('/card/<int:id>')
def card(id):
    # Tarefa #2. Exibindo o card correto pelo seu id
    card = db.get_or_404(Card, id)
    return render_template('card.html', card=card)


# Formulário para criar um card
@app.route('/form_create', methods=['GET', 'POST'])
def form_create():
    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']

        # Tarefa #2. Criar uma forma de armazenar dados no DB
        card = Card(title=title, subtitle=subtitle, text=text)
        db.session.add(card)
        db.session.commit()

        return redirect('/')
    else:
        return render_template('create_card.html')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
