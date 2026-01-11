from flask import Flask, jsonify, request
import numpy as np

app = Flask(__name__, static_folder='static', static_url_path='')

# Simple in-memory item catalog with feature vectors (toy dataset)
ITEMS = [
    {"id": 1, "title": "AI Basics", "features": [1, 0, 0, 0]},
    {"id": 2, "title": "React Intro", "features": [0, 1, 0, 0]},
    {"id": 3, "title": "Node.js Backend", "features": [0, 0, 1, 0]},
    {"id": 4, "title": "Machine Learning Crash Course", "features": [1, 0, 1, 1]},
    {"id": 5, "title": "Data Structures Overview", "features": [0, 0, 0, 1]},
    {"id": 6, "title": "Deep Learning Intro", "features": [1, 0, 1, 1]}
]


def cosine_similarity(a, b):
    a = np.array(a, dtype=float)
    b = np.array(b, dtype=float)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(np.dot(a, b) / (norm_a * norm_b))


@app.route('/')
def index():
    return app.send_static_file('index.html')


@app.route('/api/items')
def get_items():
    return jsonify(ITEMS)


@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.get_json() or {}
    liked = data.get('liked_item_ids', [])
    n = int(data.get('n', 3))

    if not liked:
        return jsonify({'error': 'No liked_item_ids provided', 'recommendations': []}), 400

    id_to_item = {it['id']: it for it in ITEMS}
    liked_items = [id_to_item[i] for i in liked if i in id_to_item]
    if not liked_items:
        return jsonify({'error': 'No valid liked items found', 'recommendations': []}), 400

    # build query vector as mean of liked feature vectors
    vectors = [np.array(it['features'], dtype=float) for it in liked_items]
    query = np.mean(vectors, axis=0)

    scores = []
    liked_set = set(liked)
    for it in ITEMS:
        if it['id'] in liked_set:
            continue
        score = cosine_similarity(query, it['features'])
        scores.append((score, it))

    scores.sort(key=lambda x: x[0], reverse=True)
    recs = [it for score, it in scores[:n]]
    return jsonify({'recommendations': recs})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
