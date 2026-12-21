"""Figures of the LLDB GPU plugin article."""
from core import t, bar, radios, frame_inputs, info_panel, select_css, snippet

FORK = "github.com/clayborg/llvm-project/blob/ebc66f26/lldb/docs/use/nvgpu-support.rst"
META = "engineering.fb.com/2026/11/09/developer-tools/extending-lldb-to-debug-applications-that-span-cpus-and-gpus/"
DN = "distai-platform@23a6c050 docs/design-notes/lldb-gpu-debugging.md"


def lldb_map(skin="zenn-dark"):
    keys = ["0", "lldb", "cpu", "gpu", "srv", "nv", "proc", "dbg", "dev", "core"]

    def box(k, role, name, sub, cls):
        return (f'<label for="s-{k}" class="box hot {role} {cls} b-{k}"><span class="nm">{name}</span>'
                f'<span class="sub">{sub}</span><span class="q">i</span></label>')
    left = ('<div class="col">'
            + box("lldb", "r1", "lldb", t("your commands", "あなたが打つコマンド"), "tall")
            + '</div>')
    tg = ('<div class="col">'
          + box("cpu", "r1", t("CPU target", "CPU のターゲット"), "x86_64", "half")
          + box("gpu", "r4", t("GPU target", "GPU のターゲット"), "nvptx64-nvidia-cuda", "half")
          + '</div>')
    srv = ('<div class="col"><div class="sv"><span class="svh">lldb-server</span>'
           + box("srv", "r2", t("Linux process plugin", "Linux のプロセス用プラグイン"), "ptrace", "in")
           + box("nv", "r3", t("NVGPU plugin", "NVGPU プラグイン"), t("NVIDIA backend", "NVIDIA 向けの実装"), "in")
           + '</div></div>')
    app = ('<div class="col">'
           + box("proc", "r2", t("your process", "あなたのプロセス"), t("CPU threads", "CPU のスレッド"), "half")
           + box("dbg", "r3", '<span class="one">libcudadebugger.so.1</span>', t("driver's debugger library", "ドライバのデバッガ用ライブラリ"), "half")
           + '</div>')
    dev = ('<div class="col">'
           + box("dev", "r4", "GPU", t("blocks, warps, threads", "ブロック、warp、スレッド"), "tall")
           + '</div>')
    w = lambda c, d: f'<div class="w {c}"><i style="animation-duration:{d}s"></i></div>'
    wires_a = f'<div class="ws">{w("a", 2.4)}{w("b", 2.4)}</div>'
    wires_b = f'<div class="ws">{w("a", 3.0)}{w("b", 3.0)}</div>'
    wires_c = f'<div class="ws">{w("a", 3.6)}{w("b", 3.6)}</div>'
    wires_d = '<div class="ws"><div class="w a"></div><div class="w b"></div></div>'
    core = (f'<label for="s-core" class="box hot r0 corebar b-core"><span class="nm">{t("GPU core file .nvcudmp", "GPU のコアファイル .nvcudmp")}</span>'
            f'<span class="sub">{t("read by lldb, no GPU needed", "lldb が読む、GPU は要らない")}</span><span class="q">i</span></label>')
    info = {
        "0": t("Click a part to read what it does.", "部品を押すと、その役目が出ます。"),
        "lldb": t("<b>lldb</b>: the debugger you type into. A debugger stops a program, shows where each thread is, reads its variables and memory, and lets it run again. LLDB is the debugger of the LLVM project. One lldb session here holds two targets at once.",
                  "<b>lldb</b>: コマンドを打つデバッガです。デバッガは、プログラムを止め、各スレッドがどこにいるかを見せ、変数やメモリを読み、また走らせる道具です。LLDB は LLVM プロジェクトのデバッガです。ここでは 1 つのセッションが 2 つのターゲットを同時に持ちます。") + '<span class="src">lldb.llvm.org</span>',
        "cpu": t("<b>CPU target</b>: the usual view of the process: its threads, native stacks and memory. <code>target select 0</code> picks it.",
                 "<b>CPU のターゲット</b>: いつものプロセスの見え方です。スレッド、ネイティブのスタック、メモリが見えます。<code>target select 0</code> で選びます。") + f'<span class="src">{FORK}</span>',
        "gpu": t("<b>GPU target</b>: added next to the CPU target when the program initializes CUDA, shown as <code>NVIDIA GPU Session</code>. Its threads are GPU threads, named by block and thread index. <code>target select 1</code> picks it.",
                 "<b>GPU のターゲット</b>: プログラムが CUDA を初期化すると CPU のターゲットの横に足され、<code>NVIDIA GPU Session</code> と表示されます。スレッドは GPU のスレッドで、ブロックとスレッドの番号で名前が付きます。<code>target select 1</code> で選びます。") + f'<span class="src">{FORK}</span>',
        "srv": t("<b>lldb-server</b>: the part that controls the process on the machine where it runs. lldb talks to it with the gdb-remote protocol. On Linux it stops and reads the process through ptrace, the kernel's interface for debuggers.",
                 "<b>lldb-server</b>: プロセスが動く機械の上で、そのプロセスを操る部分です。lldb とは gdb-remote というプロトコルで話します。Linux ではカーネルのデバッガ用の仕組みである ptrace でプロセスを止めて読みます。") + f'<span class="src">{META}</span>',
        "nv": t("<b>NVGPU plugin</b>: the NVIDIA backend of the accelerator plugin interface inside lldb-server. The interface is in LLVM 23.1; this backend is on a fork only, pinned here at ebc66f26.",
                "<b>NVGPU プラグイン</b>: lldb-server の中のアクセラレータ用プラグインの仕組みに載る NVIDIA 向けの実装です。仕組みは LLVM 23.1 に入っていますが、この実装はフォークにしかなく、ここでは ebc66f26 に固定しました。") + f'<span class="src">{FORK}</span>',
        "proc": t("<b>Your process</b>: the program being debugged, for example a training process. Its CPU threads are traced by lldb-server; its kernels run on the GPU.",
                  "<b>あなたのプロセス</b>: デバッグされるプログラムで、たとえば学習のプロセスです。CPU のスレッドは lldb-server が追い、カーネルは GPU で動きます。"),
        "dbg": t("<b>libcudadebugger.so.1</b>: the CUDA driver's debugger library, of the same version as the driver. The plugin goes through it to stop the GPU and read warps, registers and memory. The NVIDIA container toolkit mounts it only into a container that was allocated a GPU.",
                 "<b>libcudadebugger.so.1</b>: CUDA ドライバのデバッガ用ライブラリで、ドライバと同じバージョンのものが要ります。プラグインはこれを通して GPU を止め、warp、レジスタ、メモリを読みます。NVIDIA container toolkit は、GPU を割り当てたコンテナにだけこれを差し込みます。") + f'<span class="src">{DN}</span>',
        "dev": t("<b>GPU</b>: runs kernels as blocks of threads; 32 threads that run together form a warp. A debugger sees each thread.",
                 "<b>GPU</b>: カーネルをスレッドのブロックとして動かします。一緒に動く 32 スレッドが warp です。デバッガには各スレッドが見えます。"),
        "core": t("<b>GPU core file</b>: with <code>CUDA_ENABLE_COREDUMP_ON_EXCEPTION=1</code>, the driver writes the GPU's state to a <code>.nvcudmp</code> file when a kernel faults. lldb opens it as a GPU target with no process and no lldb-server, so it can be read later on another node.",
                  "<b>GPU のコアファイル</b>: <code>CUDA_ENABLE_COREDUMP_ON_EXCEPTION=1</code> を付けると、カーネルが例外を起こしたときにドライバが GPU の状態を <code>.nvcudmp</code> に書き出します。lldb はプロセスも lldb-server も無しにこれを GPU のターゲットとして開くので、あとで別のノードでも読めます。") + f'<span class="src">{DN}</span>',
    }
    body = (frame_inputs(radios("s", keys)) + '<div class="zr">' + bar("One lldb session, two targets", "1 つの lldb のセッションに 2 つのターゲット")
            + '<div class="rl">' + t('<span class="lg r1"></span> lldb on the CPU &nbsp; <span class="lg r2"></span> the CPU process &nbsp; <span class="lg r3"></span> the GPU debug path &nbsp; <span class="lg r4"></span> the GPU',
                           '<span class="lg r1"></span> CPU 側の lldb &nbsp; <span class="lg r2"></span> CPU のプロセス &nbsp; <span class="lg r3"></span> GPU のデバッグの経路 &nbsp; <span class="lg r4"></span> GPU') + '</div>'
            + f'<div class="stage">{left}{wires_a}{tg}{wires_b}{srv}{wires_c}{app}{wires_d}{dev}</div><div class="cl"><i></i></div>{core}'
            + '<div class="legend">' + t('<i class="dot"></i> commands and stops, between the parts', '<i class="dot"></i> 部品の間を行き来する命令と停止の知らせ') + '</div>'
            + info_panel(info) + "</div>")
    css = """
.stage{display:grid;grid-template-columns:12% 3% 17% 3% 19% 3% 23% 3% 1fr;align-items:center;height:236px}
.rl{font-size:12px;color:var(--mut);margin:2px 0 6px}
.lg{display:inline-block;width:18px;height:11px;vertical-align:middle;border:1px solid}
.lg.r1{background:var(--p1-bg);border-color:var(--p1)}.lg.r2{background:var(--p2-bg);border-color:var(--p2)}.lg.r3{background:var(--p3-bg);border-color:var(--p3);border-style:dashed}.lg.r4{background:var(--p4-bg);border-color:var(--p4)}
.sv{height:226px;border:2px solid var(--p2);border-radius:12px;padding:4px;display:flex;flex-direction:column;gap:5px}
.svh{font:700 13px Menlo,Consolas,monospace;text-align:center}
.in{flex:1}
.one{white-space:nowrap;font-size:11px}
.cl{width:12%;height:20px;margin-top:-6px;position:relative}.cl i{position:absolute;left:50%;top:0;bottom:0;width:2px;background:var(--line)}
.col{display:flex;flex-direction:column;justify-content:space-around;height:230px;gap:8px}
.box{display:flex;flex-direction:column;justify-content:center;padding:6px 8px;overflow:hidden}
.half{height:104px}.tall{height:226px}
.nm{font-size:13px;word-break:break-word}.sub{font-size:11px;word-break:break-word}
.ws{display:flex;flex-direction:column;justify-content:space-around;height:230px}
.w{height:2px;background:var(--line);position:relative;margin:0 1px}
.w i{position:absolute;top:-4px;left:0;width:8px;height:8px;background:var(--hi);animation:mv ease-in-out infinite}
.corebar{margin-top:0;padding:6px 12px;flex-direction:row;gap:10px;align-items:center;flex-wrap:wrap}
@keyframes mv{0%{left:0;opacity:0}15%,85%{opacity:1}100%{left:calc(100% - 8px);opacity:0}}
@media (max-width:520px){.nm{font-size:10px}.sub{font-size:9px}.box{padding:4px 3px}.q{display:none}}
""" + select_css(keys)
    still = """.w i{left:calc(50% - 4px);opacity:1}"""
    return snippet(body, css, still, skin)


CAPS = "github.com/littlemex/distai-platform/tree/151eedf6/measurements/81-lldb/blog-captures"
RAW = "github.com/littlemex/distai-platform/tree/69a9808f/measurements/81-lldb/small-programs"


def tlx_tasks(skin="zenn-dark"):
    cases = ["k", "l"]
    # per case: line of each warp (0..7) as shown for block 0, and which warps carry a breakpoint stop
    lines = {"k": ["83"] * 4 + ["71"] * 4, "l": ["89", "89", "89", "89", "83", "83", "96", "83"]}
    bps = {"k": {0, 1, 2, 3}, "l": {0, 1, 2, 3, 6}}
    rows = {"k": [("r1", "10,496", "0–127", "83", "1.1"), ("r2", "10,496", "128–255", "71", "")],
            "l": [("b", "192", "64–127", "89", ""), ("a", "10,304", "0–127", "89", "2.1"),
                  ("d", "1,344", "192–223", "96", ""), ("c", "7,872", "*", "83", ""), ("e", "1,280", "192–223", "96", "3.1")]}
    # warp cells (1-based) that belong to each row or task, mapped by threadIdx
    owns = {"k": {"r1": [1, 2, 3, 4], "r2": [5, 6, 7, 8], "def": [1, 2, 3, 4], "ws": [5, 6, 7, 8]},
            "l": {"a": [1, 2, 3, 4], "b": [3, 4], "c": [5, 6, 8], "d": [7], "e": [7], "def": [1, 2, 3, 4], "ws": [5, 6, 7, 8]}}
    keys = ["0", "def", "ws", "r1", "r2", "a", "b", "c", "d", "e"]
    warps = ""
    for c in cases:
        cells = ""
        for wi in range(8):
            role = "r1" if wi < 4 else "r2"
            ln = lines[c][wi]
            bp = '<span class="bp"></span>' if wi in bps[c] else ""
            own = " ".join(f"o-{k}" for k, cs in owns[c].items() if wi + 1 in cs)
            cells += (f'<div class="box {role} wc {own}"><span class="wn">warp {wi}</span><span class="ti">{wi*32}–{wi*32+31}</span>'
                      f'<span class="ln">{t("line " + ln, ln + " 行目")}</span>{bp}</div>')
        warps += f'<div class="wr wr-{c}">{cells}</div>'
    tasks = (f'<div class="tk"><label for="s-def" class="box hot r1 tb b-def"><span class="nm">{t("default task", "default のタスク")}</span><span class="sub">x + y</span></label>'
             f'<label for="s-ws" class="box hot r2 tb b-ws"><span class="nm">async_task num_warps=4</span><span class="sub">a + b</span></label></div>')
    tl = ""
    for c in cases:
        rr = "".join(f'<label for="s-{k}" class="row hot b-{k}"><code>{n} thread(s) threadIdx {ti}</code><code>vector-add2.py:{ln}</code>'
                     f'<code class="st">{"<span class=\"bl\">breakpoint </span>" + st if st else ""}</code></label>'
                     for k, n, ti, ln, st in rows[c])
        tl += f'<div class="tl tl-{c}">{rr}</div>'
    hl = ",".join(f"#s-{k}:checked~.zr .o-{k}" for k in keys if k != "0")
    info = {
        "0": t("Pick a stop, then click a task or a row of the thread list.", "停止を選び、タスクか thread list の行を押します。"),
        "def": t("<b>default task</b>: warps 0–3, threadIdx 0–127, <code>x + y</code>.",
                 "<b>default のタスク</b>: warp 0〜3、threadIdx 0〜127 で、<code>x + y</code> を計算します。") + '<span class="src">pypi.org/project/triton-utlx</span>',
        "ws": t("<b>async_task num_warps=4</b>: warps 4–7, threadIdx 128–255, <code>a + b</code>.",
                "<b>async_task num_warps=4</b>: warp 4〜7、threadIdx 128〜255 で、<code>a + b</code> を計算します。") + '<span class="src">pypi.org/project/triton-utlx</span>',
        "r1": t("<b>Row 1</b>: 82 × 128 = 10,496 threads, warps 0–3, at line 83.", "<b>1 行目</b>: 82 × 128 = 10,496 スレッドで、warp 0〜3 が 83 行目にいます。") + f'<span class="src">{RAW}</span>',
        "r2": t("<b>Row 2</b>: 82 × 128 = 10,496 threads, warps 4–7, at line 71.", "<b>2 行目</b>: 82 × 128 = 10,496 スレッドで、warp 4〜7 が 71 行目にいます。") + f'<span class="src">{RAW}</span>',
        "a": t("<b>Line 89</b>: 10,304 threads, warps 0–3, stopped by breakpoint 2.1.", "<b>89 行目</b>: 10,304 スレッドで、warp 0〜3 が breakpoint 2.1 で止まりました。") + f'<span class="src">{CAPS}</span>',
        "b": t("<b>Line 89</b>, no stop reason: 192 threads, warps 2 and 3 of some blocks. 192 + 10,304 = 82 × 128.", "<b>89 行目</b>で停止の理由が無い行です。一部のブロックの warp 2 と 3 の 192 スレッドで、192 + 10,304 = 82 × 128 です。") + f'<span class="src">{CAPS}</span>',
        "c": t("<b>Line 83</b>, no stop reason: 82 × 96 = 7,872 threads, warps 4, 5 and 7.", "<b>83 行目</b>で停止の理由が無い行です。82 × 96 = 7,872 スレッドで、warp 4、5、7 です。") + f'<span class="src">{CAPS}</span>',
        "d": t("<b>Line 96</b>, no stop reason: 1,344 threads, warp 6.", "<b>96 行目</b>で停止の理由が無い行です。1,344 スレッドで warp 6 です。") + f'<span class="src">{CAPS}</span>',
        "e": t("<b>Line 96</b>, breakpoint 3.1: 1,280 threads, warp 6. 1,344 + 1,280 = 82 × 32. The split changes from run to run.", "<b>96 行目</b>で breakpoint 3.1 です。1,280 スレッドで warp 6 にあたり、1,344 + 1,280 = 82 × 32 です。分かれ方は実行ごとに変わりました。") + f'<span class="src">{CAPS}</span>',
    }
    body = (frame_inputs(radios("sc", cases) + radios("s", keys)) + '<div class="zr">'
            + bar("TLX warp specialization seen by lldb on sm_120", "sm_120 の lldb で見た TLX の warp specialization")
            + '<div class="ctl"><span class="hint">' + t("stop", "停止") + '</span>'
            + '<label class="pill pk" for="sc-k">' + t("breakpoint on the kernel name", "カーネル名の breakpoint") + '</label>'
            + '<label class="pill pl" for="sc-l">' + t("breakpoints on lines 89 and 96", "89 行目と 96 行目の breakpoint") + '</label></div>'
            + tasks + f'<div class="blk0"><span class="hint wh">' + t("the 8 warps of each of the 82 running blocks", "動いていた 82 ブロックそれぞれの 8 つの warp") + '</span>' + warps + '</div>' + tl
            + '<div class="legend">' + t('<span class="bp sm"></span> warps with threads stopped by a breakpoint', '<span class="bp sm"></span> breakpoint で止まったスレッドがいる warp') + '</div>'
            + info_panel(info) + "</div>")
    css = """
#sc-k:checked~.zr .pk,#sc-l:checked~.zr .pl{background:var(--fg);color:#000}
.tk{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.tb{padding:4px 10px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.blk0{margin-top:6px}
.wh{display:block;margin-bottom:12px}
.wr{display:none;grid-template-columns:repeat(8,minmax(0,1fr));gap:4px}
#sc-k:checked~.zr .wr-k,#sc-l:checked~.zr .wr-l{display:grid}
.wc{height:78px;padding:4px 3px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.wn{font-weight:700;font-size:12px;text-shadow:0 0 3px #000}.ti{font-size:10px;text-shadow:0 0 3px #000}.ln{font:700 12px Menlo,Consolas,monospace;background:#000;padding:0 3px;border-radius:4px;margin-top:2px}
.bp{position:absolute;top:-7px;left:calc(50% - 7px);width:14px;height:14px;background:var(--hi);transform:rotate(45deg);border:2px solid #000;animation:drop 1.2s ease-out 1 both}
.bp.sm{position:relative;display:inline-block;top:2px;left:0;width:10px;height:10px;animation:none;margin-right:4px}
@keyframes drop{0%{top:-30px;opacity:0}100%{top:-7px;opacity:1}}
.tl{display:none;margin-top:8px;border:1px solid var(--line);border-radius:8px;padding:4px;background:var(--card)}
#sc-k:checked~.zr .tl-k,#sc-l:checked~.zr .tl-l{display:block}
.row{display:grid;grid-template-columns:50% 27% 23%;margin:3px 0;padding:2px 6px;border-radius:5px;font-size:12px}
.row code{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.st{color:var(--hi)}
@media (max-width:520px){.row{grid-template-columns:56% 30% 14%;font-size:9px;padding:1px 3px}.bl{display:none}.st:not(:empty)::before{content:'bp '}.tb{padding:2px 6px}.tb .nm{font-size:11px}.ctl .pill{font-size:11px;padding:1px 7px}.wn,.ti,.ln{white-space:nowrap}.wn{font-size:9px}.ti{font-size:7.5px}.ln{font-size:8px;padding:0 1px}.wc{height:64px;padding:10px 1px 3px}.wr{gap:3px}.bp{width:10px;height:10px;left:auto;right:-4px}}
""" + select_css(keys) + hl + "{box-shadow:0 0 0 3px var(--fg)}"
    still = """.bp{top:-7px;opacity:1}"""
    return snippet(body, css, still, skin)


def eager_states(skin="zenn-dark"):
    VW, VH, H = 640, 280, 44
    S = {"START": (4, 118, 100), "ATTACH": (122, 118, 100), "GPU": (238, 22, 132), "REFUSED": (254, 214, 100),
         "DETACH": (400, 118, 100), "RUNS": (536, 52, 100), "BLOCKED": (536, 184, 100)}
    svgl = {"START": "start", "ATTACH": "attach", "GPU": "GPU target", "REFUSED": "refused", "DETACH": "detach", "RUNS": "runs", "BLOCKED": "blocked"}

    def c(n):
        x, y, w = S[n]; return x + w / 2, y + H / 2
    paths = {"z": ["START", "ATTACH", "REFUSED", "DETACH", "RUNS"],
             "r": ["START", "ATTACH", "GPU", "DETACH", "RUNS"],
             "b": ["START", "ATTACH", "DETACH", "BLOCKED"]}
    # token path ends on the left edge of the last node, so the still state shows the token there
    d = lambda seq: "M" + " L".join(f"{c(n)[0]:.0f} {c(n)[1]:.0f}" for n in seq[:-1]) + f" L{S[seq[-1]][0] - 4} {c(seq[-1])[1]:.0f}"

    def dm(seq):
        pts = [c(n) for n in seq]
        out = [f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            out.append(f"L{(x1+x2)/2:.0f} {(y1+y2)/2:.0f} L{x2:.0f} {y2:.0f}")
        return " ".join(out)
    keys = ["0"] + [k.lower() for k in S]
    kind = lambda n: "ok" if n == "RUNS" else "bad" if n == "BLOCKED" else "gpu" if n == "GPU" else "mid"
    nodes = "".join(f'<g class="n n-{n.lower()} {kind(n)}"><rect x="{x}" y="{y}" width="{w}" height="{H}" rx="22"/>'
                    f'<text x="{x + w/2}" y="{y + H/2 + 7}" text-anchor="middle">{svgl[n]}</text></g>' for n, (x, y, w) in S.items())
    edges = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto"><path d="M0 0L10 5L0 10z"/></marker></defs>'
             + "".join(f'<path class="e eg-{k}" d="{dm(p)}"/>' for k, p in paths.items()))
    toks = "".join(f'<circle class="tok tk-{k}" r="6" style="offset-path:path(\'{d(p)}\')"/>' for k, p in paths.items())
    hits = "".join(f'<label for="s-{n.lower()}" class="hit" style="left:{x/VW*100:.2f}%;top:{y/VH*100:.2f}%;width:{w/VW*100:.2f}%;height:{H/VH*100:.2f}%"></label>' for n, (x, y, w) in S.items())
    info = {
        "0": t("Pick how the process was started, then click a state.", "プロセスの起動のしかたを選び、状態を押します。"),
        "start": t("<b>start</b>: lazy loading is the default, and EAGER loads every module at start.",
                   "<b>start</b>: lazy loading が既定で、EAGER は起動時に全部を読み込みます。") + '<span class="src">docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/lazy-loading.html</span>',
        "attach": t("<b>attach</b>: lldb stops every CPU thread and reads the stacks.",
                    "<b>attach</b>: lldb が CPU のスレッドを全部止めてスタックを読みます。") + f'<span class="src">{DN}</span>',
        "gpu": t("<b>GPU target</b>: only for an EAGER process. Warps, registers and memory of the running kernels become visible.", "<b>GPU target</b>: EAGER のプロセスでだけできます。走っているカーネルの warp、レジスタ、メモリが見えます。") + f'<span class="src">{DN}</span>',
        "refused": t("<b>refused</b>: for a lazy process the driver answers <code>Late attaching of a debugger that does not support CUDA lazy loading is not supported.</code> The CPU side stays usable.",
                     "<b>refused</b>: lazy のプロセスには、ドライバが <code>Late attaching of a debugger that does not support CUDA lazy loading is not supported.</code> と答えます。CPU 側はそのまま見られます。") + f'<span class="src">{DN}</span>',
        "detach": t("<b>detach</b>: lldb lets the process go.", "<b>detach</b>: lldb がプロセスを手放します。") + f'<span class="src">{DN}</span>',
        "runs": t("<b>runs</b>: the process keeps running. Every lazy process did.", "<b>runs</b>: プロセスが動き続けます。lazy のプロセスはすべてこちらでした。") + f'<span class="src">{DN}</span>',
        "blocked": t("<b>blocked</b>: the next CUDA call never returns. This happened to EAGER processes only; the table in the text lists them.",
                     "<b>blocked</b>: 次の CUDA の呼び出しから戻りません。EAGER のプロセスでだけ起き、内訳は本文の表にあります。") + f'<span class="src">{DN}</span>',
    }
    body = (frame_inputs(radios("sc", ["z", "r", "b"]) + radios("s", keys)) + '<div class="zr">'
            + bar("What happened after lldb let go", "lldb が手放したあとに起きたこと")
            + '<div class="ctl"><span class="hint">' + t("started with", "起動") + '</span>'
            + '<label class="pill pz" for="sc-z">' + t("lazy loading, the default", "既定の lazy loading") + '</label>'
            + '<label class="pill pr" for="sc-r">' + t("EAGER, resumed", "EAGER で戻った") + '</label>'
            + '<label class="pill pb" for="sc-b">' + t("EAGER, blocked", "EAGER で戻らなかった") + "</label></div>"
            + f'<div class="sm"><svg viewBox="0 0 {VW} {VH}">{edges}{toks}{nodes}</svg>{hits}</div>'
            + '<div class="legend">' + t("solid green, runs: keeps running &nbsp; dashed pink, blocked: never returns &nbsp; dotted orange, GPU target: GPU visible<br>thick line: selected start &nbsp; thin dashed line: other starts",
                                         "緑の実線の runs: 動き続ける &nbsp; 桃色の破線の blocked: 戻らない &nbsp; 橙の点線の GPU target: GPU が見える<br>太い線: 選んだ起動 &nbsp; 細い破線: ほかの起動") + '</div>'
            + info_panel(info) + "</div>")
    sel = "\n".join(f"#s-{k}:checked~.zr .i-{k}{{display:block}}" + (f"#s-{k}:checked~.zr .n-{k} rect{{stroke:var(--fg);stroke-width:5}}" if k != "0" else "") for k in keys)
    css = """
#sc-z:checked~.zr .pz,#sc-r:checked~.zr .pr,#sc-b:checked~.zr .pb{background:var(--fg);color:#000}
.sm{position:relative;width:100%}.sm svg{display:block;width:100%;height:auto}
.e{fill:none;stroke:var(--line);stroke-width:2;stroke-dasharray:6 5;opacity:.5;marker-mid:url(#ah)}
#ah path{fill:var(--fg)}
#sc-z:checked~.zr .eg-z,#sc-r:checked~.zr .eg-r,#sc-b:checked~.zr .eg-b{stroke:var(--fg);stroke-dasharray:none;stroke-width:4;opacity:1}
.n rect{fill:#0d1b2b;stroke:var(--p2);stroke-width:2}
.n.ok rect{fill:#0f2a19;stroke:var(--p1);stroke-width:3}
.n.gpu rect{fill:#2a1708;stroke:var(--p4);stroke-dasharray:2 4;stroke-width:3}
.n.bad rect{fill:#2c0d1d;stroke:var(--bad);stroke-dasharray:8 4;stroke-width:3}
.n text{fill:var(--fg);font:700 20px Menlo,Consolas,monospace}
.hit{position:absolute;cursor:pointer;border-radius:999px}.hit:hover{box-shadow:0 0 0 2px var(--fg)}
.tok{fill:var(--hi);display:none;offset-rotate:0deg;animation:run 6s ease-in-out infinite}
#sc-z:checked~.zr .tk-z,#sc-r:checked~.zr .tk-r,#sc-b:checked~.zr .tk-b{display:block}
@keyframes run{0%{offset-distance:0%}85%,100%{offset-distance:100%}}
""" + sel
    still = """.tok{offset-distance:100%}"""
    return snippet(body, css, still, skin)


def proxy_stacks(skin="zenn-dark"):
    cases = ["so", "ef"]
    keys = ["0", "snd", "rcv", "wire", "px"]
    stk = {"so": (["__send", "…", "ncclSocketProgress", "…", "ncclProxyProgress"],
                  ["__sched_yield", "ncclProxyProgress"]),
           "ef": (["__sched_yield", "ncclProxyProgress"],
                  ["efa_rdm_pke_copy_payload_to_ope", "…", "fi_cq_read", "…", "nccl_net_ofi_test"])}
    wire = {"so": ("NCCL_NET=Socket", "TCP", "1.73 s"), "ef": ("EFA × 2", t("through host memory", "ホストのメモリ経由"), "0.205 s")}

    def col(frames, busy):
        role = "r4" if busy else "r0"
        tag = t("proxy thread: doing work", "proxy スレッド: 仕事をしている") if busy else t("proxy thread: spins in sched_yield", "proxy スレッド: sched_yield で回っている")
        fr = "".join(f'<code class="om">{f}</code>' if f == "…" else f"<code>{f}</code>" for f in frames)
        return f'<label for="s-px" class="box hot {role} stk b-px"><span class="sub">{tag}</span>{fr}</label>'
    panes = ""
    for c in cases:
        s, r = stk[c]
        a, b, tm = wire[c]
        panes += (f'<div class="pane pn-{c}">'
                  f'<div>{col(s, c == "so")}</div>'
                  f'<label for="s-wire" class="mid hot b-wire"><span class="nm">{a}</span><span class="sub">{b}</span>'
                  f'<span class="line"><i></i><i class="d2"></i></span><span class="tm">{tm}</span><span class="sub">{t("median of 5 broadcasts, 3.2 GiB", "3.2 GiB の broadcast 5 回の中央値")}</span></label>'
                  f'<div>{col(r, c == "ef")}</div></div>')
    hdr = (f'<div class="hdr"><label for="s-snd" class="box hot r1 hd b-snd"><span class="nm">{t("sender", "送る側")}</span><span class="sub">{t("sender rank, node B", "送る側の rank、ノード B")}</span></label>'
           f'<div></div>'
           f'<label for="s-rcv" class="box hot r2 hd b-rcv"><span class="nm">{t("receiver", "受ける側")}</span><span class="sub">{t("1 of 6 receiver ranks, node A", "受ける側の 6 rank のうち 1 つ、ノード A")}</span></label></div>')
    info = {
        "0": t("Pick the transport, then click a part.", "経路を選び、部品を押します。"),
        "snd": t("<b>Sender</b>: one rank on node B broadcasts 3.2 GiB of weights to 6 ranks on node A. This is the shape of the weight sync, run outside miles.",
                 "<b>送る側</b>: ノード B の 1 つの rank が、3.2 GiB の重みをノード A の 6 つの rank に broadcast します。重みの同期と同じ形の broadcast を miles の外で流しました。") + f'<span class="src">{DN}</span>',
        "rcv": t("<b>Receiver</b>: one of the 6 ranks on node A that receive the weights.", "<b>受ける側</b>: ノード A で重みを受け取る 6 つの rank のうちの 1 つです。") + f'<span class="src">{DN}</span>',
        "px": t("<b>Proxy thread</b>: the CPU thread of NCCL that drives the network transfers; each side has its own. Only the frames named in the text are shown, and <code>…</code> marks the frames left out.",
                "<b>proxy スレッド</b>: ネットワークの転送を進める NCCL の CPU のスレッドで、両側がそれぞれ持っています。本文で名前を挙げたフレームだけを載せ、<code>…</code> は省いたフレームを表します。") + f'<span class="src">{DN}</span>',
        "wire": t("<b>Transport</b>: <code>NCCL_NET=Socket</code> sends over TCP. EFA sends through aws-ofi-nccl and libfabric, and libfabric copies the payload on the CPU.",
                  "<b>経路</b>: <code>NCCL_NET=Socket</code> は TCP で送ります。EFA は aws-ofi-nccl と libfabric を通して送り、libfabric が CPU で中身をコピーします。") + f'<span class="src">{DN}</span>',
    }
    body = (frame_inputs(radios("sc", cases) + radios("s", keys)) + '<div class="zr">'
            + bar("The proxy thread's stack tells the transport", "proxy スレッドのスタックで経路が分かる")
            + '<div class="ctl"><span class="hint">' + t("transport", "経路") + '</span>'
            + '<label class="pill pso" for="sc-so">Socket</label><label class="pill pef" for="sc-ef">EFA</label></div>'
            + hdr + panes
            + '<div class="legend">' + t('<span class="lg r4"></span> busy stack &nbsp; <span class="lg r0"></span> spinning stack, no pattern', '<span class="lg r4"></span> 仕事をしているスタック &nbsp; <span class="lg r0"></span> 回っているスタック、模様なし') + '</div>'
            + info_panel(info) + "</div>")
    css = """
#sc-so:checked~.zr .pso,#sc-ef:checked~.zr .pef{background:var(--fg);color:#000}
.hdr{display:grid;grid-template-columns:38% 1fr 38%;gap:6px;align-items:center}
.hd{padding:4px 10px;display:flex;flex-direction:column}
.pane{display:none;grid-template-columns:38% minmax(0,1fr) 38%;gap:6px;margin-top:6px;align-items:start}
#sc-so:checked~.zr .pn-so,#sc-ef:checked~.zr .pn-ef{display:grid}
.stk{padding:5px 8px;display:flex;flex-direction:column;gap:1px;min-height:150px}
.stk .om{background:none;color:var(--mut)}
.stk code{font-size:10.5px;line-height:1.3;background:#000;padding:0 4px;border-radius:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mid{display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:40px;cursor:pointer}
.line{display:block;position:relative;width:100%;height:2px;background:var(--line);margin:10px 0}
.line i{position:absolute;top:-6px;left:0;width:22px;height:13px;background:var(--p4-bg);border:1px solid var(--p4);animation:mv 2.4s linear infinite}
.pn-so .line i{animation-duration:6s}
.line i.d2{animation-delay:-1.2s}.pn-so .line i.d2{animation-delay:-3s}
@keyframes mv{0%{left:0;opacity:0}10%,90%{opacity:1}100%{left:calc(100% - 22px);opacity:0}}
.tm{font:700 15px Menlo,Consolas,monospace;color:var(--hi)}
.lg{display:inline-block;width:18px;height:11px;vertical-align:middle;border:1px solid}
.lg.r4{background:var(--p4-bg);border-color:var(--p4)}.lg.r0{background:var(--card);border-color:var(--mut)}
@media (max-width:520px){.stk code{font-size:9px;white-space:normal;word-break:break-all}.stk{min-height:0;padding:4px;border-radius:10px}.mid{padding-top:20px}.tm{font-size:12px}.hd .sub{font-size:10px}.mid .sub{font-size:9px}.mid .nm{font-size:11px;word-break:break-all}}
""" + select_css(keys)
    still = """.line::after{content:"";position:absolute;right:-8px;top:-6px;border:7px solid transparent;border-left-color:var(--fg)}
.line i{left:calc(30% - 11px);opacity:1}
.line i.d2{left:calc(65% - 11px)}"""
    return snippet(body, css, still, skin)
