import threading
import webbrowser
from app import app

if __name__ == "__main__":
    # Automatically open the browser after a short delay
    threading.Timer(1.5, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    
    # Run the Flask application
    app.run(port=5000, debug=False)
