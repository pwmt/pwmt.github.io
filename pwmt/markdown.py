from markdown import markdown
from markupsafe import Markup


def render_markdown(text):
    return Markup(markdown(text, extensions=['codehilite', 'extra', 'toc']))
