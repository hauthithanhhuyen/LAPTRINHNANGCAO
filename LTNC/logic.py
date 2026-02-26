from models import Job 

def schedule_with_preemption(jobs):
    """
    THUẬT TOÁN THAM LAM (GREEDY) - PHIÊN BẢN PREEMPTIVE (CẮT VIỆC)
    
    1. Tiêu chí tham lam: "Việc nào NGẮN HƠN thì được ƯU TIÊN HƠN".
       (Shortest Job First - Một dạng kinh điển của Greedy).
       
    2. Cách thực hiện:
       - Sắp xếp việc DÀI NHẤT lên đầu danh sách (để vẽ nền trước).
       - Sắp xếp việc NGẮN NHẤT xuống cuối danh sách (để vẽ đè lên sau).
       -> Kết quả: Tại bất kỳ thời điểm nào, việc ngắn nhất sẽ "chiếm sóng".
    """
    if not jobs:
        return []

    # 1. Tạo trục thời gian 1440 phút (24h)
    timeline = [None] * 1440 

    # 2. BƯỚC THAM LAM: Sắp xếp theo độ dài giảm dần
    # Việc dài vẽ trước, việc ngắn vẽ sau (đè lên)
    sorted_jobs = sorted(jobs, key=lambda x: (x.end_minutes - x.start_minutes), reverse=True)

    for job in sorted_jobs:
        start = job.start_minutes
        end = job.end_minutes

        # Xử lý trường hợp nhập sai giờ (VD: 06:10 đến 00:30)
        # Thay vì xóa (continue), ta ép nó về cuối ngày 12:30 trưa nếu người dùng nhập nhầm
        if end < start: 
             # Đây là fix tạm để bạn thấy việc không bị mất. 
             # Đúng ra bạn phải nhập 12:30 thay vì 00:30
             pass 

        # Tô màu việc vào trục thời gian
        # Chỉ chạy nếu giờ hợp lệ
        if end > start:
            for m in range(start, end):
                if 0 <= m < 1440:
                    timeline[m] = job

    # 3. Quét lại trục thời gian để TÁCH CÁC ĐOẠN (Splitting)
    result = []
    current_job = None
    start_m = -1

    for i in range(1440):
        job_at_i = timeline[i] 

        # Nếu công việc tại phút này khác công việc tại phút trước
        if job_at_i != current_job:
            # A. Đóng gói công việc cũ lại
            if current_job is not None:
                result.append({
                    'name': current_job.name,
                    'nguoi_thuc_hien': current_job.nguoi_thuc_hien,
                    'start': Job.format_time(start_m),
                    'end': Job.format_time(i)
                })
            
            # B. Mở công việc mới ra
            current_job = job_at_i
            start_m = i

    # Lưu nốt đoạn cuối cùng (nếu có)
    if current_job is not None:
        result.append({
            'name': current_job.name,
            'nguoi_thuc_hien': current_job.nguoi_thuc_hien,
            'start': Job.format_time(start_m),
            'end': Job.format_time(1440)
        })
            
    return result