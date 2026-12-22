import io, os
from pathlib import Path
from flask import Flask, flash, redirect, render_template, request, send_file, url_for
from werkzeug.utils import secure_filename
from config import Config
from database.models import init_db, add_operation, get_recent_operations, get_counts
from encryption.encrypt import encrypt_bytes
from encryption.decrypt import decrypt_bytes
from encryption.crypto import CryptoError
app=Flask(__name__); app.config.from_object(Config)
Path(app.instance_path).mkdir(parents=True,exist_ok=True); init_db(app.config['DATABASE'])
def read_upload(f):
    if not f or not f.filename: raise ValueError('Choose a file before continuing.')
    name=secure_filename(f.filename)
    if not name: raise ValueError('The filename is not valid.')
    data=f.read(app.config['MAX_CONTENT_LENGTH']+1)
    if len(data)>app.config['MAX_CONTENT_LENGTH']: raise ValueError('File exceeds the 16 MB project limit.')
    if not data: raise ValueError('The selected file is empty.')
    return name,data
@app.errorhandler(413)
def too_large(e): flash('File exceeds the 16 MB project limit.','error'); return redirect(request.referrer or url_for('index'))
@app.route('/')
def index(): return render_template('index.html',counts=get_counts(app.config['DATABASE']),operations=get_recent_operations(app.config['DATABASE'],6))
@app.route('/encrypt',methods=['GET','POST'])
def encrypt():
    if request.method=='GET': return render_template('encrypt.html')
    try:
        name,data=read_upload(request.files.get('file')); pw=request.form.get('password',''); confirm=request.form.get('confirm_password','')
        if len(pw)<8: raise ValueError('Use a password with at least 8 characters.')
        if pw!=confirm: raise ValueError('Password confirmation does not match.')
        result=encrypt_bytes(data,pw); out=f'{Path(name).stem}.enc'
        add_operation(app.config['DATABASE'],'encrypt',name,out,len(data))
        return send_file(io.BytesIO(result),as_attachment=True,download_name=out,mimetype='application/octet-stream')
    except (ValueError,CryptoError) as e: flash(str(e),'error'); return redirect(url_for('encrypt'))
@app.route('/decrypt',methods=['GET','POST'])
def decrypt():
    if request.method=='GET': return render_template('decrypt.html')
    try:
        name,data=read_upload(request.files.get('file')); pw=request.form.get('password','')
        if not pw: raise ValueError('Enter the original password.')
        plain=decrypt_bytes(data,pw); out=Path(name).stem or 'decrypted-file'
        add_operation(app.config['DATABASE'],'decrypt',name,out,len(plain))
        return send_file(io.BytesIO(plain),as_attachment=True,download_name=out,mimetype='application/octet-stream')
    except (ValueError,CryptoError) as e: flash(str(e),'error'); return redirect(url_for('decrypt'))
@app.route('/history')
def history(): return render_template('history.html',operations=get_recent_operations(app.config['DATABASE'],100),counts=get_counts(app.config['DATABASE']))
@app.route('/health')
def health(): return {'status':'ok'}
if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=os.environ.get('FLASK_DEBUG')=='1')