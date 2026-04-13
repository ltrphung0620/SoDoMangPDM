from pathlib import Path
import subprocess, html, textwrap, sys, shutil

def choose_output_dir():
    candidates = [Path("/mnt/data"), Path(__file__).resolve().parent / "output"]
    for candidate in candidates:
        try:
            candidate.mkdir(exist_ok=True, parents=True)
            probe = candidate / ".write_test"
            probe.write_text("", encoding="utf-8")
            probe.unlink()
            return candidate
        except OSError:
            continue
    raise OSError("No writable output directory is available.")

out = choose_output_dir()

def find_dot_executable():
    dot_cmd = shutil.which("dot")
    if dot_cmd:
        return dot_cmd
    if sys.platform.startswith("win"):
        candidates = [
            Path("C:/Program Files/Graphviz/bin/dot.exe"),
            Path("C:/Program Files (x86)/Graphviz/bin/dot.exe"),
        ]
        candidates.extend(Path("C:/Program Files").glob("Graphviz*/bin/dot.exe"))
        candidates.extend(Path("C:/Program Files (x86)").glob("Graphviz*/bin/dot.exe"))
        for candidate in candidates:
            if candidate.exists():
                return str(candidate)
    return None

if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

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

edges = [
    ("A01","A02"),("A01","A04"),("A01","A05"),
    ("A02","A03"),("A03","A11"),
    ("A04","A06"),("A04","A07"),("A04","A08"),
    ("A05","A09"),("A05","A10"),
    ("A06","A13"),("A06","A15"),("A06","A17"),
    ("A07","A24"),("A07","A25"),("A07","A26"),
    ("A08","A27"),
    ("A09","A10"),("A09","A12"),("A09","A14"),("A09","A16"),
    ("A10","A12"),("A10","A14"),("A10","A16"),("A10","A18"),("A10","A20"),("A10","A37"),
    ("A11","A12"),("A11","A13"),("A11","A14"),("A11","A15"),("A11","A16"),("A11","A27"),("A11","A37"),
    ("A12","A13"),("A12","A14"),("A12","A19"),("A12","A25"),("A12","A27"),("A12","A35"),
    ("A13","A23"),("A13","A32"),
    ("A14","A15"),("A14","A16"),("A14","A26"),
    ("A15","A32"),
    ("A16","A17"),("A16","A18"),
    ("A17","A19"),("A17","A32"),
    ("A18","A19"),("A18","A34"),
    ("A19","A20"),("A19","A32"),
    ("A20","A21"),("A20","A24"),("A20","A26"),("A20","A35"),
    ("A21","A22"),("A21","A23"),("A21","A28"),
    ("A22","A32"),("A23","A32"),("A24","A32"),("A25","A32"),("A26","A32"),
    ("A27","A28"),("A27","A29"),("A27","A32"),
    ("A28","A29"),("A28","A30"),
    ("A29","A30"),("A29","A31"),("A29","A32"),
    ("A30","A32"),("A30","A33"),("A30","A34"),
    ("A31","A32"),
    ("A32","A33"),("A32","A36"),
    ("A33","A34"),("A33","A35"),("A33","A36"),
    ("A34","A36"),("A35","A36"),
    ("A36","A38"),("A37","A38"),("A38","A39"),("A39","A40"),
]

critical_edges = {
    ("A01","A05"),("A05","A09"),("A09","A10"),("A10","A12"),("A12","A14"),("A14","A16"),
    ("A16","A17"),("A17","A19"),("A19","A20"),("A20","A21"),("A21","A28"),("A28","A29"),
    ("A29","A30"),("A30","A32"),("A32","A33"),("A33","A34"),("A33","A35"),
    ("A34","A36"),("A35","A36"),("A36","A38"),("A38","A39"),("A39","A40")
}
critical_nodes = {u for e in critical_edges for u in e} | {v for e in critical_edges for v in e}

stages = {
    "Khởi tạo & Phân tích": ["A01","A02","A03","A04","A05"],
    "Thiết kế": ["A06","A07","A08","A09","A10","A11"],
    "Phát triển lõi": ["A12","A13","A14","A15","A16","A17","A18","A19","A20","A21"],
    "Web/App nghiệp vụ": ["A22","A23","A24","A25","A26","A27","A28","A29","A30","A31"],
    "Kiểm thử & Triển khai": ["A32","A33","A34","A35","A36","A37","A38","A39","A40"]
}

def esc(s): return html.escape(s)
def wrap(s, width=20): return "<BR/>".join(esc(x) for x in textwrap.wrap(s, width=width))

def node_label(code):
    d = data[code]
    return f'''<
<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="0" CELLPADDING="0">
  <TR>
    <TD COLSPAN="3" ALIGN="CENTER">
      <TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">
        <TR><TD WIDTH="174" HEIGHT="20"><FONT POINT-SIZE="10">{d["dur"]}</FONT></TD></TR>
      </TABLE>
    </TD>
  </TR>
  <TR>
    <TD>
      <TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">
        <TR><TD WIDTH="34" HEIGHT="22"><FONT POINT-SIZE="10">{d["ES"]}</FONT></TD></TR>
        <TR><TD WIDTH="34" HEIGHT="22"><FONT POINT-SIZE="10">{d["LS"]}</FONT></TD></TR>
      </TABLE>
    </TD>
    <TD>
      <TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4">
        <TR><TD WIDTH="100" HEIGHT="44"><B>{code}</B><BR/><FONT POINT-SIZE="10">{wrap(d["name"], 20)}</FONT></TD></TR>
      </TABLE>
    </TD>
    <TD>
      <TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">
        <TR><TD WIDTH="34" HEIGHT="22"><FONT POINT-SIZE="10">{d["EF"]}</FONT></TD></TR>
        <TR><TD WIDTH="34" HEIGHT="22"><FONT POINT-SIZE="10">{d["LF"]}</FONT></TD></TR>
      </TABLE>
    </TD>
  </TR>
  <TR>
    <TD COLSPAN="3" ALIGN="CENTER">
      <TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">
        <TR><TD WIDTH="174" HEIGHT="20"><FONT POINT-SIZE="10">{d["Float"]}</FONT></TD></TR>
      </TABLE>
    </TD>
  </TR>
</TABLE>
>'''

def build(full=True):
    lines = []
    lines.append('digraph G {')
    lines.append('graph [rankdir=LR, splines=ortho, nodesep=0.35, ranksep=0.6, pad=0.25, bgcolor="white", compound=true, fontname="Arial"];')
    lines.append('node [shape=plain, fontname="Arial"];')
    lines.append('edge [arrowsize=0.7, penwidth=1.1, fontname="Arial"];')
    groups = stages if full else {"Đường găng": [c for c in sum(stages.values(), []) if c in critical_nodes]}
    for i, (gname, codes) in enumerate(groups.items()):
        lines.append(f'subgraph cluster_{i} {{')
        lines.append('style="rounded,dashed"; color="gray60";')
        lines.append(f'label="{gname}";')
        for c in codes:
            style = 'color="red3", penwidth=2.2' if c in critical_nodes else 'color="black", penwidth=1.1'
            if not full:
                style = 'color="red3", penwidth=2.2'
            lines.append(f'{c} [label={node_label(c)}, {style}];')
        lines.append('}')
    use_edges = edges if full else [e for e in edges if e in critical_edges]
    for u, v in use_edges:
        if (u, v) in critical_edges:
            lines.append(f'{u} -> {v} [color="red3", penwidth=2.2];')
        else:
            lines.append(f'{u} -> {v} [color="black", penwidth=1.0];')
    lines.append('legend [shape=plain, label=<')
    lines.append('<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4">')
    lines.append('<TR><TD COLSPAN="2"><B>Ghi chú vị trí các ô</B></TD></TR>')
    lines.append('<TR><TD>Ô trên cùng</TD><TD>Thời lượng công việc (Duration)</TD></TR>')
    lines.append('<TR><TD>Ô trái trên</TD><TD>ES - Thời điểm bắt đầu sớm nhất</TD></TR>')
    lines.append('<TR><TD>Ô trái dưới</TD><TD>LS - Thời điểm bắt đầu muộn nhất</TD></TR>')
    lines.append('<TR><TD>Ô giữa</TD><TD>Mã hoạt động và tên hoạt động</TD></TR>')
    lines.append('<TR><TD>Ô phải trên</TD><TD>EF - Thời điểm kết thúc sớm nhất</TD></TR>')
    lines.append('<TR><TD>Ô phải dưới</TD><TD>LF - Thời điểm kết thúc muộn nhất</TD></TR>')
    lines.append('<TR><TD>Ô dưới cùng</TD><TD>Float - Độ dự trữ thời gian</TD></TR>')
    lines.append('<TR><TD>Màu đỏ</TD><TD>Hoạt động và quan hệ thuộc đường găng</TD></TR>')
    lines.append('</TABLE>>];')
    lines.append('}')
    return "\n".join(lines)

dot_cmd = find_dot_executable()
if not dot_cmd:
    raise FileNotFoundError("Khong tim thay Graphviz 'dot'. Hay cai Graphviz hoac them dot.exe vao PATH.")

stem = "pdm_aon_cpm_complete"
dot = out / f"{stem}.dot"
svg = out / f"{stem}.svg"
png = out / f"{stem}.png"

dot.write_text(build(full=True), encoding="utf-8")
subprocess.run([dot_cmd, "-Tsvg", str(dot), "-o", str(svg)], check=True)
subprocess.run([dot_cmd, "-Tpng", "-Gdpi=180", str(dot), "-o", str(png)], check=True)
dot.unlink(missing_ok=True)

print("Da tao:")
print(svg)
print(png)


