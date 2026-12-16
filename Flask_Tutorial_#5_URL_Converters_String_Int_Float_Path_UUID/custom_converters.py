from werkzeug.routing import BaseConverter

from L3_FlaskTuturial import app

# Example: A converter that turns /tags/python+flask+api into ['python', 'flask', 'api']

class ListConverter(BaseConverter):
    def to_python(self, value):
        return value.split('+')

    def to_url(self, values):
        return '+'.join(super().to_url(v) for v in values)

# Register it with Flask 

app.url_map.converters['list'] = ListConverter

@app.route('/tags/<list:tag_list>')
def filter_tags(tag_list):
    return f"Tags: {tag_list} | Type: {type(tag_list).__name__}"

if __name__ == '__main__':
    app.run(debug=True)