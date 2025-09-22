from app.database import load_data
from app.routes import app

# Load CSV data into SQLite
load_data()

# Run Flask server
if __name__ == "__main__":
    app.run(debug=True)
