import sys, json, urllib.request, urllib.error, pathlib, time
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,QTextEdit,QSlider,QProgressBar,QFileDialog,QMessageBox,QFrame)
API='http://127.0.0.1:8000'

def api(path, data=None, timeout=600):
    body=None if data is None else json.dumps(data,ensure_ascii=False).encode('utf-8')
    req=urllib.request.Request(API+path,data=body,headers={'Content-Type':'application/json'} if body else {})
    with urllib.request.urlopen(req,timeout=timeout) as r: return r.read(),dict(r.headers)
class Worker(QThread):
    done=Signal(bytes,dict); failed=Signal(str)
    def __init__(self,text,voice,speed,audio_format): super().__init__(); self.text=text; self.voice=voice; self.speed=speed; self.audio_format=audio_format
    def run(self):
        try:
            raw,h=api('/api/tts/generate',{'text':self.text,'voice_id':self.voice or None,'speed':self.speed,'format':self.audio_format})
            self.done.emit(raw,h)
        except Exception as e: self.failed.emit(str(e))
class Studio(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle('NGÔI SAO XANH VOICE STUDIO'); self.resize(1180,780); self.audio=None; self.audio_type='audio/mpeg'; self.audio_format='mp3'
        self.setStyleSheet('QMainWindow,QWidget{background:#101a16;color:#e9efe9;font-family:Segoe UI} QLabel#muted{color:#a8b8ad} QFrame#panel{background:#192720;border:1px solid #30483a;border-radius:14px} QTextEdit,QComboBox{background:#0e1713;border:1px solid #385342;border-radius:9px;padding:10px;color:#f3f6f2} QPushButton{background:#c5a34b;color:#142017;border:0;border-radius:9px;padding:11px 18px;font-weight:700} QPushButton:disabled{background:#58645c;color:#b8c0b9} QSlider::groove:horizontal{height:6px;background:#425348;border-radius:3px} QSlider::handle:horizontal{background:#d2b45e;width:16px;margin:-5px 0;border-radius:8px}')
        root=QWidget(); self.setCentralWidget(root); v=QVBoxLayout(root); v.setContentsMargins(26,22,26,22); v.setSpacing(16)
        head=QHBoxLayout(); title=QLabel('✦  NGÔI SAO XANH'); title.setStyleSheet('font-size:25px;font-weight:800;color:#e1c36b'); sub=QLabel('VOICE STUDIO  /  PHÒNG THU ÂM AI'); sub.setObjectName('muted'); head.addWidget(title); head.addStretch(); head.addWidget(sub); v.addLayout(head)
        status=QFrame(); status.setObjectName('panel'); sh=QHBoxLayout(status); self.status=QLabel('Đang kết nối bộ máy giọng đọc…'); self.status.setObjectName('muted'); sh.addWidget(self.status); sh.addStretch(); v.addWidget(status)
        row=QHBoxLayout(); left=QFrame(); left.setObjectName('panel'); left.setMaximumWidth(280); lv=QVBoxLayout(left); lv.addWidget(QLabel('THIẾT LẬP GIỌNG ĐỌC')); lv.addWidget(QLabel('Giọng đọc')); self.voice=QComboBox(); lv.addWidget(self.voice); lv.addSpacing(12); lv.addWidget(QLabel('Tốc độ')); self.speed=QSlider(Qt.Horizontal); self.speed.setRange(75,150); self.speed.setValue(100); self.speedlabel=QLabel('1.00×'); self.speed.valueChanged.connect(lambda x:self.speedlabel.setText(f'{x/100:.2f}×')); lv.addWidget(self.speed); lv.addWidget(self.speedlabel); lv.addSpacing(12); lv.addWidget(QLabel('Định dạng xuất')); self.format=QComboBox(); self.format.addItem('MP3 – dung lượng gọn','mp3'); self.format.addItem('WAV – âm thanh không nén','wav'); lv.addWidget(self.format); lv.addStretch(); row.addWidget(left)
        right=QFrame(); right.setObjectName('panel'); rv=QVBoxLayout(right); top=QHBoxLayout(); top.addWidget(QLabel('NỘI DUNG BIÊN TẬP')); top.addStretch(); self.count=QLabel('0 ký tự'); self.count.setObjectName('muted'); top.addWidget(self.count); rv.addLayout(top)
        self.editor=QTextEdit(); self.editor.setPlaceholderText('Nhập hoặc dán nội dung cần chuyển thành giọng nói…'); self.editor.setText('Kính chào quý vị và các đồng chí. Đây là bản thử nghiệm phòng thu âm trí tuệ nhân tạo Ngôi Sao Xanh.'); self.editor.textChanged.connect(lambda:self.count.setText(f'{len(self.editor.toPlainText()):,} ký tự')); rv.addWidget(self.editor,1)
        actions=QHBoxLayout(); self.make=QPushButton('▶  TẠO GIỌNG ĐỌC'); self.make.clicked.connect(self.generate); self.play=QPushButton('Nghe thử'); self.play.setEnabled(False); self.play.clicked.connect(self.preview); self.save=QPushButton('↓  TẢI MP3/WAV'); self.save.setEnabled(False); self.save.clicked.connect(self.export); actions.addWidget(self.make); actions.addWidget(self.play); actions.addWidget(self.save); rv.addLayout(actions); self.progress=QProgressBar(); self.progress.setRange(0,0); self.progress.hide(); rv.addWidget(self.progress); row.addWidget(right,1); v.addLayout(row,1)
        foot=QLabel('NGÔI SAO XANH VOICE STUDIO • Chọn MP3/WAV trước khi tạo • Xử lý qua engine cục bộ'); foot.setObjectName('muted'); v.addWidget(foot); self.refresh()
    def refresh(self):
        try:
            b,_=api('/health',timeout=4); h=json.loads(b); self.status.setText(f"Engine: {h.get('engine','')}  |  Thiết bị: {h.get('device','CPU')}  |  Trạng thái: {h.get('status','')}")
            b,_=api('/voices',timeout=8); voices=json.loads(b); self.voice.clear()
            for x in voices:
                if isinstance(x,dict): self.voice.addItem(x.get('name') or x.get('label') or x.get('id'),x.get('id'))
            if self.voice.count()==0: self.voice.addItem('Giọng mặc định','')
        except Exception as e: self.status.setText('Chưa kết nối engine: '+str(e))
    def generate(self):
        text=self.editor.toPlainText().strip()
        if not text: QMessageBox.warning(self,'Thiếu nội dung','Hãy nhập văn bản trước khi tạo giọng.'); return
        self.make.setEnabled(False); self.progress.show(); self.status.setText('Đang tổng hợp giọng nói trên máy…')
        self.audio_format=self.format.currentData() or 'mp3'; self.worker=Worker(text,self.voice.currentData(),self.speed.value()/100,self.audio_format); self.worker.done.connect(self.finished); self.worker.failed.connect(self.failed); self.worker.start()
    def finished(self,data,headers):
        self.audio=data; ct=headers.get('Content-Type','audio/mpeg'); self.audio_type=ct;
        if self.audio_format == 'mp3' and 'mpeg' not in ct.lower(): self.audio_format = 'wav' if 'wav' in ct.lower() else self.audio_format
        self.progress.hide(); self.make.setEnabled(True); self.play.setEnabled(True); self.save.setEnabled(True); self.status.setText(f'Hoàn thành • {len(data)/1024:.1f} KB • {ct}')
    def failed(self,msg): self.progress.hide(); self.make.setEnabled(True); self.status.setText('Tạo giọng không thành công'); QMessageBox.critical(self,'Lỗi tạo giọng',msg)
    def preview(self):
        try:
            from PySide6.QtMultimedia import QMediaPlayer,QAudioOutput
            from PySide6.QtCore import QUrl
            import tempfile
            suffix='.mp3' if self.audio_format == 'mp3' else '.wav'; p=pathlib.Path(tempfile.gettempdir())/('ngoi_sao_xanh_preview'+suffix); p.write_bytes(self.audio)
            self.player=QMediaPlayer(); self.output=QAudioOutput(); self.player.setAudioOutput(self.output); self.player.setSource(QUrl.fromLocalFile(str(p))); self.player.play()
        except Exception as e: QMessageBox.information(self,'Nghe thử','Không mở được trình phát: '+str(e))
    def export(self):
        if not self.audio:return
        suffix='.mp3' if self.audio_format == 'mp3' else '.wav'; path,_=QFileDialog.getSaveFileName(self,'Lưu âm thanh','ban_tin'+suffix,'Âm thanh (*'+suffix+')')
        if path: pathlib.Path(path).write_bytes(self.audio); self.status.setText('Đã lưu: '+path)
if __name__=='__main__':
    app=QApplication(sys.argv); w=Studio(); w.show(); sys.exit(app.exec())
