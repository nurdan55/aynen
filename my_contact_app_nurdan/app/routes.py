
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import os, json, bcrypt
from pathlib import Path
bp = Blueprint('main', __name__)
BASE = Path(__file__).resolve().parents[1]
DATA_DIR = BASE / 'data'
DATA_DIR.mkdir(parents=True, exist_ok=True)
MESSAGES_FILE = DATA_DIR / 'messages.json'
if not MESSAGES_FILE.exists():
    MESSAGES_FILE.write_text('[]', encoding='utf-8')

ADMIN_USER = os.environ.get('ADMIN_USER', 'admin2')
ADMIN_HASH = os.environ.get('ADMIN_HASH', '$2b$12$7z7nDrBn1.KwdU4tCjW6eOEeAXTie9xvRMcrsANKjOzDmm/QoMlm.')

def check_password(pw: str) -> bool:
    if not ADMIN_HASH:
        return False
    try:
        return bcrypt.checkpw(pw.encode('utf-8'), ADMIN_HASH.encode('utf-8'))
    except Exception:
        return False

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/profile')
def profile():
    return render_template('profile.html')

@bp.route('/send', methods=['POST'])
def send():
    name = (request.form.get('name') or '').strip()
    email = (request.form.get('email') or '').strip()
    message = (request.form.get('message') or '').strip()
    if not (name and email and message):
        flash('Lütfen tüm alanları doldurun.', 'error')
        return redirect(url_for('main.index'))
    with open(MESSAGES_FILE, 'r+', encoding='utf-8') as f:
        data = json.load(f)
        data.append({'name': name, 'email': email, 'message': message})
        f.seek(0); f.truncate(0)
        json.dump(data, f, ensure_ascii=False, indent=2)
    flash('Mesaj başarıyla gönderildi. Teşekkürler!', 'success')
    return redirect(url_for('main.index'))

@bp.route('/admin/login', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        user = (request.form.get('username') or '').strip()
        pw = (request.form.get('password') or '').strip()
        if user == ADMIN_USER and check_password(pw):
            session['admin'] = True
            return redirect(url_for('main.admin_dashboard'))
        flash('Kullanıcı adı veya parola hatalı.','error')
        return redirect(url_for('main.admin_login'))
    return render_template('admin_login.html')

@bp.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    flash('Çıkış yapıldı.','success')
    return redirect(url_for('main.index'))

@bp.route('/admin')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('main.admin_login'))
    with open(MESSAGES_FILE, 'r', encoding='utf-8') as f:
        messages = json.load(f)
    return render_template('admin_dashboard.html', messages=messages)
