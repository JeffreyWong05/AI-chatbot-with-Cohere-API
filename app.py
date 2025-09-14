import cohere
from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # CSRF protection

class Form(FlaskForm):
    text = StringField('Enter text to search', validators=[DataRequired()])
    submit = SubmitField('Submit')

# Initialize the new V2 client once
co = cohere.ClientV2(api_key="SUcnF2GjjYYJpTl0y484Tc1SSbsvvY0gkcQFWPA2")

@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()
    output = None

    if form.validate_on_submit():
        user_input = form.text.data

        # Prepare a single user message
        messages = [
            {"role": "user", "content": user_input}
        ]

        # Call the chat endpoint
        response = co.chat(
            model="command-nightly",
            messages=messages,
            max_tokens=300,
            temperature=0.9
        )

        # Extract the assistant’s reply
        output = response.message.content[0].text

    return render_template('home.html', form=form, output=output)

if __name__ == "__main__":
    app.run(debug=True)