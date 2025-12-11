from flask import Flask
import os
import datetime

app = Flask(_name_)

@app.route('/')
def home():
    return """
    <h1>🚀 Hello from Render!</h1>
    <p>Aplikasi Flask sederhana berhasil di-deploy.</p>
    <p><a href="/status">Lihat status API</a></p>
    """

@app.route('/status')
def status():
    return {
        "message": "ada ghanif, alif, harris, arif",
        "platform": "Render (Free Tier)",
        "timestamp": datetime.datetime.now().isoformat(),
        "deployed_by": "Kelompok 6"
    }

if _name_ == '_main_':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
