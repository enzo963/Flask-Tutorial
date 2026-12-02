from flask import Flask
import uuid

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the Flask URL Converter Demo! Try visiting /user/alice, /post/42, /price/19.99, /files/documents/2026/report.pdf, or /item/123e4567-e89b-12d3-a456-426614174000"

# 1. STRING CONVERTER (Default)
# Matches: /user/alice
# Fails (404): /user/alice/profile (because of the extra slash)
@app.route('/user/<username>')  # Same as <string:username>
def show_user(username):
    return f"User: {username} | Type: {type(username).__name__}"

# 2. INTEGER CONVERTER
# Matches: /post/42
# Fails (404): /post/-5 (no negatives), /post/3.14 (no decimals), /post/abc
@app.route('/post/<int:post_id>')
def show_post(post_id):
    next_post = post_id + 1  # Already an int, so math works immediately!
    return f"Post ID: {post_id} | Next Post: {next_post} | Type: {type(post_id).__name__}"

# 3. FLOAT CONVERTER
# Matches: /price/19.99
# Fails (404): /price/20 (must have a decimal point!), /price/-4.5
@app.route('/price/<float:amount>')
def show_price(amount):
    tax = amount * 0.10
    return f"Price: ${amount:.2f} | Tax: ${tax:.2f} | Type: {type(amount).__name__}"

# 4. PATH CONVERTER
# Matches: /files/documents/2026/report.pdf
# Captures everything after /files/, including slashes
@app.route('/files/<path:filepath>')
def show_file(filepath):
    return f"File Path: {filepath} | Type: {type(filepath).__name__}"

# 5. UUID CONVERTER
# Matches: /item/123e4567-e89b-12d3-a456-426614174000
# Fails (404): /item/12345 (must be a valid 36-character UUID)
@app.route('/item/<uuid:item_uuid>')
def show_item(item_uuid):
    # item_uuid is an actual Python uuid.UUID object, not a string
    return f"Item UUID: {item_uuid} | Version: {item_uuid.version} | Type: {type(item_uuid).__name__}"

if __name__ == '__main__':
    app.run(debug=True)


