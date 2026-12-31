# Adaptive Learn AI

## Run
    pip install -r requirements.txt
    python app.py          # open http://127.0.0.1:5000
    python test_app.py     # tests

It runs with SQLite and a built-in graph. To use the stack in your slides, set these before starting:

- MySQL: create database `adaptivelearn`, then set MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD.
- Neo4j: set NEO4J_URI (e.g. bolt://localhost:7687), NEO4J_USER, NEO4J_PASSWORD.

## How it works
1. TF-IDF + cosine similarity (scikit-learn) matches the goal text to concepts.
2. The graph adds every prerequisite and sorts them topologically.
3. Quiz scores (pass mark 70%) mark topics mastered, revise, ready or locked.

Files: data.py (syllabus), engine.py (graph and recommendation), db.py, app.py (routes), templates/, static/.
