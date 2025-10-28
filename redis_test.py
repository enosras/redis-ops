#an example from the generative ai in the spirit of vibe coding

from flask import Flask
from redis import Redis

app = Flask(__name__)

# Connect to Redis. Adjust host and port if needed.
# For a local Redis server, 'localhost' and 6379 are common defaults.
redis_client = Redis(host='127.0.0.1', port=6379, db=0, decode_responses=True)

@app.route('/')
def index():
    redis_client.incr('page_hits')  # Increment a counter in Redis
    hits = redis_client.get('page_hits')  # Get the current counter value
    return f"This page has been visited {hits} times."

@app.route('/test')
def trial_thread():
    print(redis_client.incr('page_hits'))



if __name__ == '__main__':
    app.run(debug=True)
