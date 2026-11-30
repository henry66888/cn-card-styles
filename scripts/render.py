# -*- coding: utf-8 -*-
"""3:4 图卡渲染驱动

把「生成 HTML」和「Chrome 截图」串起来。字体必须和 HTML 同源，
所以这里起一个临时 HTTP 服务，根目录就是工作目录。

用法:
    python render.py --work <工作目录> --style chalk --scale 2
    python render.py --work <工作目录> --style all --out ./out

--style   cartoon / whiteboard / chalk / marker / note / stick / line / bauhaus / all
"""
import argparse
import functools
import http.server
import os
import shutil
import socketserver
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
FONTS = os.path.join(SKILL, "assets", "fonts")
TPL = os.path.join(SKILL, "assets", "template")
SHOOT = os.path.join(HERE, "shoot.js")

HANDDRAWN = ["cartoon", "whiteboard", "chalk", "marker", "note", "stick", "line"]


def seed(work):
    """工作目录为空时把模板铺进去（styles.py + handkit.py + bauhaus/）"""
    os.makedirs(work, exist_ok=True)
    pairs = [
        (os.path.join(TPL, "styles.py"), os.path.join(work, "styles.py")),
        (os.path.join(HERE, "handkit.py"), os.path.join(work, "handkit.py")),
        (os.path.join(HERE, "shoot.js"), os.path.join(work, "shoot.js")),
    ]
    for src, dst in pairs:
        if os.path.exists(src) and not os.path.exists(dst):
            shutil.copy2(src, dst)
            print("铺模板:", os.path.basename(dst))
    bh_src, bh_dst = os.path.join(TPL, "bauhaus"), os.path.join(work, "bauhaus")
    if os.path.isdir(bh_src):
        os.makedirs(bh_dst, exist_ok=True)
        for name in os.listdir(bh_src):
            if name.endswith(".py"):
                dst = os.path.join(bh_dst, name)
                if not os.path.exists(dst):
                    shutil.copy2(os.path.join(bh_src, name), dst)
                    print("铺模板: bauhaus/" + name)


def port_open(port):
    import socket
    s = socket.socket()
    try:
        s.connect(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        s.close()


def ensure_fonts(work):
    """字体必须放在 HTML 同级。包内不带大字体文件，首次运行时从官方源下载（SIL OFL 1.1）。"""
    dst = os.path.join(work, "fonts")
    os.makedirs(dst, exist_ok=True)

    # 官方开源字体直链（SIL OFL 1.1）。下载后缓存在 work/fonts/ 里。
    FONT_URLS = {
        "LongCang-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/longcang/LongCang-Regular.ttf",
        "MaShanZheng-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/mashanzheng/MaShanZheng-Regular.ttf",
        "ZCOOLXiaoWei-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/zcoolxiaowei/ZCOOLXiaoWei-Regular.ttf",
        "ZCOOLKuaiLe-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/zcoolkuaile/ZCOOLKuaiLe-Regular.ttf",
        "NotoSansSC-VF.ttf": "https://github.com/notofonts/noto-cjk/raw/main/Sans/Variable/TTF/Subset/NotoSansSC-VF.ttf",
        "Inter-Variable.ttf": "https://github.com/rsms/inter/raw/master/docs/font-files/InterVariable.ttf",
    }

    import urllib.request
    for name, url in FONT_URLS.items():
        path = os.path.join(dst, name)
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        print(f"下载字体: {name} ...")
        try:
            urllib.request.urlretrieve(url, path)
            print(f"  完成 ({os.path.getsize(path) // 1024} KB)")
        except Exception as e:
            print(f"  失败: {e}")
            print("  提示：可手动把对应 TTF 放到工作目录的 fonts/ 下，文件名需与上表一致。")
            # 不中断，让后续流程继续（可能部分字体缺失）

    # 如果 skill 包里 assets/fonts 还有文件（兼容旧版），也复制过来
    if os.path.isdir(FONTS):
        for f in os.listdir(FONTS):
            if f.lower().endswith((".ttf", ".otf", ".woff2")):
                d = os.path.join(dst, f)
                if not os.path.exists(d):
                    try:
                        shutil.copy2(os.path.join(FONTS, f), d)
                    except OSError:
                        pass


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(root, port):
    handler = functools.partial(Quiet, directory=root)
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def run(cmd, **kw):
    env = dict(os.environ)
    env["PYTHONPATH"] = HERE + os.pathsep + env.get("PYTHONPATH", "")
    kw.setdefault("env", env)
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print("命令失败:", " ".join(str(c) for c in cmd))
        print(r.stdout[-1500:])
        print(r.stderr[-1500:])
        raise SystemExit(1)
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, help="含 styles.py 的工作目录")
    ap.add_argument("--style", default="all")
    ap.add_argument("--scale", type=int, default=2)
    ap.add_argument("--out", default=None)
    ap.add_argument("--port", type=int, default=8791)
    ap.add_argument("--init", action="store_true", help="只铺模板，不渲染")
    a = ap.parse_args()

    work = os.path.abspath(a.work)
    out = os.path.abspath(a.out or os.path.join(work, "out"))
    seed(work)
    if a.init:
        print("模板就绪:", work)
        return
    ensure_fonts(work)

    styles = HANDDRAWN if a.style == "all" else [s for s in a.style.split(",") if s]
    do_bh = a.style == "all" or "bauhaus" in a.style.split(",")
    styles = [s for s in styles if s in HANDDRAWN]

    port = a.port
    while port_open(port) and port < a.port + 30:
        port += 1
    httpd = serve(work, port)
    time.sleep(0.4)

    # 可选：work/names.json 里写 {"s01":"01-封面","c03":"03-第二条"} 换成中文文件名
    names = "{}"
    nj = os.path.join(work, "names.json")
    if os.path.exists(nj):
        names = open(nj, encoding="utf-8").read().strip() or "{}"
    try:
        # 手绘/卡通风格
        if styles:
            run([sys.executable, os.path.join(work, "styles.py")] + styles, cwd=work)
            run(["node", SHOOT, f"http://127.0.0.1:{port}/_sampler.html",
                 out, str(a.scale), "all", names], cwd=work)
        # 包豪斯
        if do_bh:
            bh = os.path.join(work, "bauhaus")
            if os.path.exists(os.path.join(bh, "build.py")):
                run([sys.executable, os.path.join(bh, "build.py")], cwd=bh)
                run(["node", SHOOT, f"http://127.0.0.1:{port}/bauhaus/_cards.html",
                     os.path.join(out, "bauhaus"), str(a.scale), "all", names], cwd=work)
    finally:
        httpd.shutdown()
    print("输出目录:", out)


if __name__ == "__main__":
    main()
