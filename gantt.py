from datetime import date, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# =========================
# 1) CẤU HÌNH DỰ ÁN
# =========================
PROJECT_START = date(2026, 4, 1)   # ngày bắt đầu dự án
WORKING_DAYS_PER_WEEK = 6           # 6 ngày/tuần
OUTPUT_FILE = "gantt_chart_pdm.jpg"

# =========================
# 2) DỮ LIỆU PDM
# =========================
data = {
    "A01": {"name":"Phân tích yêu cầu chi tiết","dur":5,"ES":0,"EF":5,"LS":0,"LF":5,"Float":0},
    "A02": {"name":"Xây dựng Product Backlog","dur":4,"ES":5,"EF":9,"LS":9,"LF":13,"Float":4},
    "A03": {"name":"Lập kế hoạch Sprint tổng thể","dur":3,"ES":9,"EF":12,"LS":13,"LF":16,"Float":4},
    "A04": {"name":"Thiết kế Use Case Diagram","dur":4,"ES":5,"EF":9,"LS":28,"LF":32,"Float":23},
    "A05": {"name":"Thiết kế luồng nghiệp vụ chính","dur":4,"ES":5,"EF":9,"LS":5,"LF":9,"Float":0},
    "A06": {"name":"Thiết kế UI wireframe web khách hàng","dur":5,"ES":9,"EF":14,"LS":32,"LF":37,"Float":23},
    "A07": {"name":"Thiết kế UI wireframe web quản trị","dur":4,"ES":9,"EF":13,"LS":66,"LF":70,"Float":57},
    "A08": {"name":"Thiết kế UI wireframe app soát vé","dur":4,"ES":9,"EF":13,"LS":51,"LF":55,"Float":42},
    "A09": {"name":"Thiết kế cơ sở dữ liệu","dur":5,"ES":9,"EF":14,"LS":9,"LF":14,"Float":0},
    "A10": {"name":"Thiết kế kiến trúc hệ thống","dur":5,"ES":14,"EF":19,"LS":14,"LF":19,"Float":0},
    "A11": {"name":"Thiết lập môi trường phát triển","dur":3,"ES":12,"EF":15,"LS":16,"LF":19,"Float":4},
    "A12": {"name":"Xây dựng backend Auth & RBAC","dur":6,"ES":19,"EF":25,"LS":19,"LF":25,"Float":0},
    "A13": {"name":"Xây dựng frontend Auth","dur":5,"ES":25,"EF":30,"LS":66,"LF":71,"Float":41},
    "A14": {"name":"Xây dựng module quản lý sự kiện","dur":6,"ES":25,"EF":31,"LS":25,"LF":31,"Float":0},
    "A15": {"name":"Xây dựng giao diện khách hàng xem sự kiện","dur":5,"ES":31,"EF":36,"LS":71,"LF":76,"Float":40},
    "A16": {"name":"Xây dựng module cấu hình sơ đồ ghế và giá vé","dur":6,"ES":31,"EF":37,"LS":31,"LF":37,"Float":0},
    "A17": {"name":"Xây dựng giao diện sơ đồ ghế động","dur":7,"ES":37,"EF":44,"LS":37,"LF":44,"Float":0},
    "A18": {"name":"Xây dựng cơ chế giữ ghế tạm thời","dur":6,"ES":37,"EF":43,"LS":38,"LF":44,"Float":1},
    "A19": {"name":"Xây dựng giỏ hàng và đặt vé","dur":5,"ES":44,"EF":49,"LS":44,"LF":49,"Float":0},
    "A20": {"name":"Tích hợp thanh toán trực tuyến","dur":6,"ES":49,"EF":55,"LS":49,"LF":55,"Float":0},
    "A21": {"name":"Phát hành vé điện tử QR Code","dur":4,"ES":55,"EF":59,"LS":55,"LF":59,"Float":0},
    "A22": {"name":"Gửi vé qua Email/SMS","dur":4,"ES":59,"EF":63,"LS":72,"LF":76,"Float":13},
    "A23": {"name":"Xây dựng lịch sử giao dịch khách hàng","dur":4,"ES":59,"EF":63,"LS":72,"LF":76,"Float":13},
    "A24": {"name":"Xây dựng module quản lý đơn hàng và hỗ trợ","dur":5,"ES":55,"EF":60,"LS":71,"LF":76,"Float":16},
    "A25": {"name":"Xây dựng module quản lý nhân viên","dur":4,"ES":25,"EF":29,"LS":72,"LF":76,"Float":47},
    "A26": {"name":"Xây dựng dashboard báo cáo bán vé và doanh thu","dur":6,"ES":55,"EF":61,"LS":70,"LF":76,"Float":15},
    "A27": {"name":"Xây dựng app đăng nhập cho nhân viên soát vé","dur":4,"ES":25,"EF":29,"LS":55,"LF":59,"Float":30},
    "A28": {"name":"Xây dựng chức năng tải và đồng bộ dữ liệu vé","dur":5,"ES":59,"EF":64,"LS":59,"LF":64,"Float":0},
    "A29": {"name":"Xây dựng chức năng quét mã QR","dur":6,"ES":64,"EF":70,"LS":64,"LF":70,"Float":0},
    "A30": {"name":"Xây dựng offline mode cho app soát vé","dur":6,"ES":70,"EF":76,"LS":70,"LF":76,"Float":0},
    "A31": {"name":"Xây dựng thống kê cá nhân cho nhân viên soát vé","dur":3,"ES":70,"EF":73,"LS":73,"LF":76,"Float":3},
    "A32": {"name":"Kiểm thử chức năng từng module","dur":6,"ES":76,"EF":82,"LS":76,"LF":82,"Float":0},
    "A33": {"name":"Kiểm thử tích hợp end-to-end","dur":5,"ES":82,"EF":87,"LS":82,"LF":87,"Float":0},
    "A34": {"name":"Load test hệ thống","dur":4,"ES":87,"EF":91,"LS":87,"LF":91,"Float":0},
    "A35": {"name":"Security test","dur":4,"ES":87,"EF":91,"LS":87,"LF":91,"Float":0},
    "A36": {"name":"Sửa lỗi và tối ưu hệ thống","dur":6,"ES":91,"EF":97,"LS":91,"LF":97,"Float":0},
    "A37": {"name":"Chuẩn bị môi trường triển khai","dur":4,"ES":19,"EF":23,"LS":93,"LF":97,"Float":74},
    "A38": {"name":"Deploy và kiểm thử sau triển khai","dur":3,"ES":97,"EF":100,"LS":97,"LF":100,"Float":0},
    "A39": {"name":"UAT nghiệm thu","dur":3,"ES":100,"EF":103,"LS":100,"LF":103,"Float":0},
    "A40": {"name":"Bàn giao sản phẩm","dur":2,"ES":103,"EF":105,"LS":103,"LF":105,"Float":0},
}

critical_edges = {
    ("A01","A05"),("A05","A09"),("A09","A10"),("A10","A12"),("A12","A14"),("A14","A16"),
    ("A16","A17"),("A17","A19"),("A19","A20"),("A20","A21"),("A21","A28"),("A28","A29"),
    ("A29","A30"),("A30","A32"),("A32","A33"),("A33","A34"),("A33","A35"),
    ("A34","A36"),("A35","A36"),("A36","A38"),("A38","A39"),("A39","A40")
}

critical_nodes = {u for u, v in critical_edges} | {v for u, v in critical_edges}

# =========================
# 3) HÀM TÍNH NGÀY LÀM VIỆC
#    6 ngày/tuần: nghỉ Chủ nhật
# =========================
def add_workdays(start_date: date, workdays: int) -> date:
    """
    Cộng 'workdays' ngày làm việc vào start_date.
    Nếu workdays = 0 thì trả luôn start_date.
    Làm 6 ngày/tuần: nghỉ Chủ nhật.
    """
    current = start_date
    added = 0
    while added < workdays:
        if current.weekday() != 6:  # 6 = Sunday
            added += 1
            if added == workdays:
                break
        current += timedelta(days=1)
    return current

def get_task_dates(project_start: date, es: int, dur: int):
    """
    ES là offset ngày làm việc tính từ PROJECT_START.
    dur là số ngày làm việc của task.
    """
    start = add_workdays(project_start, es)
    end = add_workdays(start, dur - 1)  # ngày làm việc cuối cùng của task
    return start, end

# =========================
# 4) CHUẨN BỊ DỮ LIỆU CHO GANTT
# =========================
tasks = []

# sort theo ES trước, nếu trùng thì theo mã task
sorted_codes = sorted(data.keys(), key=lambda x: (data[x]["ES"], x))

for code in sorted_codes:
    d = data[code]
    start_date, end_date = get_task_dates(PROJECT_START, d["ES"], d["dur"])
    tasks.append({
        "code": code,
        "name": d["name"],
        "start": start_date,
        "end": end_date,
        "duration": d["dur"],
        "float": d["Float"],
        "is_critical": code in critical_nodes
    })

# =========================
# 5) VẼ GANTT CHART
# =========================
fig_height = max(12, len(tasks) * 0.42)
fig, ax = plt.subplots(figsize=(22, fig_height))

y_positions = list(range(len(tasks)))
bar_height = 0.65

for i, task in enumerate(tasks):
    start_num = mdates.date2num(task["start"])
    end_num = mdates.date2num(task["end"] + timedelta(days=1))  # để thanh bar kéo hết ngày cuối
    width = end_num - start_num

    color = "#d62728" if task["is_critical"] else "#4e79a7"

    ax.barh(
        y=i,
        width=width,
        left=start_num,
        height=bar_height,
        align="center",
        color=color,
        edgecolor="black",
        linewidth=0.8
    )

    # label trên thanh
    label = f'{task["code"]} ({task["duration"]}d)'
    ax.text(
        start_num + width / 2,
        i,
        label,
        ha="center",
        va="center",
        fontsize=8,
        color="white",
        fontweight="bold"
    )

# trục Y
ax.set_yticks(y_positions)
ax.set_yticklabels([f'{t["code"]} - {t["name"]}' for t in tasks], fontsize=9)
ax.invert_yaxis()

# trục X
ax.xaxis_date()
ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m/%Y"))
plt.xticks(rotation=45, ha="right")

# grid
ax.grid(axis="x", linestyle="--", alpha=0.4)

# tiêu đề
ax.set_title("Gantt Chart from PDM", fontsize=16, fontweight="bold", pad=16)
ax.set_xlabel("Timeline")
ax.set_ylabel("Tasks")

# mốc bàn giao
handover_task = next(t for t in tasks if t["code"] == "A40")
handover_date = handover_task["end"]
handover_x = mdates.date2num(handover_date)
ax.axvline(handover_x, linestyle="--", linewidth=1.2)
ax.text(
    handover_x,
    -1.2,
    f'Bàn giao: {handover_date.strftime("%d/%m/%Y")}',
    rotation=0,
    fontsize=10,
    fontweight="bold",
    ha="left",
    va="bottom"
)

# chú thích
from matplotlib.patches import Patch
legend_items = [
    Patch(facecolor="#4e79a7", edgecolor="black", label="Task thường"),
    Patch(facecolor="#d62728", edgecolor="black", label="Critical task"),
]
ax.legend(handles=legend_items, loc="upper right")

plt.tight_layout()
plt.savefig(OUTPUT_FILE, format="jpg", dpi=300, bbox_inches="tight")
plt.show()

print(f"Đã xuất file: {OUTPUT_FILE}")
print(f"Ngày bàn giao dự kiến: {handover_date.strftime('%d/%m/%Y')}")