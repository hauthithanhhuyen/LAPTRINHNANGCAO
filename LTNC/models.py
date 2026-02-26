from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Job(db.Model):
    # Tên bảng trong SQL
    __tablename__ = 'cong_viec'

    id = db.Column(db.Integer, primary_key=True)
    
    # --- SỬA Ở ĐÂY: Dùng db.Unicode để lưu tiếng Việt ---
    ten_cong_viec = db.Column(db.Unicode(100), nullable=False)   # Đã sửa String -> Unicode
    nguoi_thuc_hien = db.Column(db.Unicode(50), nullable=False)  # Đã sửa String -> Unicode
    
    # Các cột ngày tháng/giờ giữ nguyên String cũng được vì không có dấu
    ngay_lam = db.Column(db.String(10), nullable=False)
    gio_bat_dau = db.Column(db.String(10), nullable=False)
    gio_ket_thuc = db.Column(db.String(10), nullable=False)

    # --- Mapping giữ nguyên ---
    @property
    def name(self):
        return self.ten_cong_viec

    @property
    def start_str(self):
        return self.gio_bat_dau

    @property
    def end_str(self):
        return self.gio_ket_thuc

    @property
    def start_minutes(self):
        return self._parse_time(self.gio_bat_dau)

    @property
    def end_minutes(self):
        return self._parse_time(self.gio_ket_thuc)

    def _parse_time(self, time_str):
        if not time_str: return 0
        try:
            h, m = map(int, time_str.split(':'))
            return h * 60 + m
        except ValueError:
            return 0

    @staticmethod
    def format_time(minutes):
        h = minutes // 60
        m = minutes % 60
        return f"{h:02d}:{m:02d}"