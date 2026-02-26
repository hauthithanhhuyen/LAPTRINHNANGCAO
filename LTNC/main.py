from flask import Flask, render_template, request, redirect, url_for
from models import db, Job
from logic import schedule_with_preemption
from datetime import date
import urllib.parse # Thêm cái này để xử lý tên server có dấu gạch chéo

app = Flask(__name__)

# --- CẤU HÌNH KẾT NỐI SQL SERVER CỦA BẠN ---
# Server: DESKTOP-IC090G4\HUYEN
# User: sa
# Pass: 123
# Database: LTNC (Nếu tên khác thì bạn sửa chữ LTNC bên dưới nhé)

# Xử lý tên server có dấu '\' để không bị lỗi
server = 'DESKTOP-IC090G4\\HUYEN' 
database = 'LTNC' 
username = 'sa'
password = '123'
driver = 'SQL Server'

# Tạo chuỗi kết nối
connection_string = f'mssql+pyodbc://{username}:{password}@{server}/{database}?driver={driver}'

app.config['SQLALCHEMY_DATABASE_URI'] = connection_string
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Khởi tạo DB
db.init_app(app)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Lấy ngày hiện tại
    today_str = date.today().strftime('%Y-%m-%d')
    view_date = request.args.get('view_date', today_str)

    if request.method == 'POST':
        # --- XỬ LÝ XÓA DỮ LIỆU ---
        if 'clear' in request.form:
            # Chỉ xóa công việc của ngày đang xem
            Job.query.filter_by(ngay_lam=view_date).delete()
            db.session.commit()
            
        # --- XỬ LÝ THÊM MỚI ---
        else:
            name_val = request.form.get('name')
            assignee_val = request.form.get('assignee')
            start_val = request.form.get('start')
            end_val = request.form.get('end')
            
            # Lấy ngày nhập (nếu không nhập thì lấy ngày đang xem)
            work_date_val = request.form.get('work_date', view_date)

            if name_val and start_val and end_val:
                # Lưu vào SQL Server (Dùng tên cột Tiếng Việt trong models.py)
                new_job = Job(
                    ten_cong_viec=name_val,
                    nguoi_thuc_hien=assignee_val,
                    ngay_lam=work_date_val,
                    gio_bat_dau=start_val,
                    gio_ket_thuc=end_val
                )
                db.session.add(new_job)
                db.session.commit()
                return redirect(url_for('index', view_date=work_date_val))

        return redirect(url_for('index', view_date=view_date))

    # --- LẤY DỮ LIỆU TỪ SQL RA ---
    try:
        jobs_from_db = Job.query.filter_by(ngay_lam=view_date).all()
        # Gọi logic tách lịch
        optimized_list = schedule_with_preemption(jobs_from_db)
        error_msg = None
    except Exception as e:
        jobs_from_db = []
        optimized_list = []
        error_msg = f"Lỗi kết nối SQL: {e}. Hãy kiểm tra lại tên Database có phải là 'LTNC' không?"

    return render_template('index.html', schedule=optimized_list, view_date=view_date, error=error_msg)

if __name__ == '__main__':
    app.run(debug=True)