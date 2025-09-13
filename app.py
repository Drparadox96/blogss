from flask import Flask, render_template, abort
import os, markdown

app = Flask(__name__)

ARTICLES_DIR = "articles"

def load_articles():
    articles = {}
    for fname in os.listdir(ARTICLES_DIR):
        if fname.endswith(".md"):
            slug = fname.replace(".md", "")
            with open(os.path.join(ARTICLES_DIR, fname), "r", encoding="utf-8") as f:
                content = f.read()
                html = markdown.markdown(content)
                articles[slug] = {
                    "title": content.splitlines()[0].replace("# ", "") if content else slug,
                    "content": html,
                }
    return articles

@app.route("/")
def index():
    articles = load_articles()
    return render_template("index.html", articles=articles)

@app.route("/article/<slug>")
def article(slug):
    articles = load_articles()
    if slug not in articles:
        abort(404)
    return render_template("article.html", article=articles[slug])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
