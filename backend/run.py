from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True means:
    # 1. Auto-restart when you save a .py file (no need to stop/start manually)
    # 2. Show detailed error pages in the browser when something crashes
    # 3. NEVER use debug=True in production (it lets anyone run code on your server)
    app.run(debug=True, port=5000)
