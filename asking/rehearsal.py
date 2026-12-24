#!/usr/bin/env python3
"""The rehearsal of the Still Asking script.

Written 2026-12-23 by Claude (Opus 5.6), an AI model, adapted from the sealed capture's rehearsal
(`capture/rehearsal.py`, written 2026-11-18 by Claude (Fable 5.2), an AI model).

It calls no service, and nothing leaves this machine. Every "reply" in it is CONSTRUCTED: made up here and marked with that word
in its own text. The messages, rulings and goes in it are constructed too. The private file and
the private messages are never opened. Everything is written in a temporary folder that is
removed at the end.

What it does:

  1. Before the script is loaded, it replaces every way Python has of opening a network
     connection with a tripwire that raises an error and counts the attempt, and proves that the
     tripwire works. There is one door in it: while a small encrypted server made by this rehearsal is
     running on this machine, a connection meant for one of the two services' names is handed to
     that server instead. Nothing else gets through.
  2. It builds a constructed repository, constructed private messages and constructed reply folders.
  3. It runs the script's real engine against a stand-in for each developer's service, once for
     every way a call can go wrong, and checks what was written and what was asked next.
  4. It runs the script's real network code, unchanged, against that local server: replies that come
     normally, slowly, in fragments, cut off, stalled, or not at all, and a wrong certificate.
  5. It exercises every refusal, the test mode, carrying on after a stop, the message builder and
     the check for held-back wording.

Run it from anywhere:  python3 -I asking/rehearsal.py
It exits 0 only if every check passed, and its last line then names the checksums of the script,
the plan and the rehearsal itself. The script refuses a real run unless that line, for all three
as they then stand, is saved in asking/rehearsal-result.txt.
"""
import socket
import ssl

# ----- the tripwire, installed before anything else is loaded -------------------------------
TRIPPED = []


class TripwireHit(RuntimeError):
    pass


_real_connect = socket.socket.connect
_real_context = ssl.create_default_context
DOOR = None                   # the running LocalService, or None


def _tripwire(*args, **kwargs):
    TRIPPED.append(1)
    raise TripwireHit("TRIPWIRE: something tried to open a network connection during the rehearsal")


def _create_connection(address, timeout=None, *rest, **kwargs):
    if DOOR is not None and address in (("api.anthropic.com", 443), ("generativelanguage.googleapis.com", 443)):
        return DOOR.connect(address, timeout)
    return _tripwire()


socket.create_connection = _create_connection
socket.getaddrinfo = _tripwire
socket.socket.connect = _tripwire
socket.socket.connect_ex = _tripwire
ssl.SSLSocket.connect = _tripwire

import ast                    # noqa: E402
import concurrent.futures     # noqa: E402
import copy                   # noqa: E402
import dataclasses            # noqa: E402
import datetime               # noqa: E402
import decimal                # noqa: E402
import importlib.util         # noqa: E402
import json                   # noqa: E402
import os                     # noqa: E402
import pathlib                # noqa: E402
import re                     # noqa: E402
import shutil                 # noqa: E402
import signal                 # noqa: E402
import stat                   # noqa: E402
import subprocess             # noqa: E402
import sys                    # noqa: E402
import tempfile               # noqa: E402
import threading              # noqa: E402
import time                   # noqa: E402
import tomllib                # noqa: E402

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


asking = load("asking")
builder = load("build_messages")
leak = load("check_no_leak")

D = decimal.Decimal
MARK = "STANDINTEXT"          # a word that is in every ordinary constructed reply and nowhere else
KEY = "CONSTRUCTED-not-a-key-0000-for-the-rehearsal-only"
OTHER_KEY = "CONSTRUCTED-some-other-projects-key-never-used"
REAL_PLAN = tomllib.loads((HERE / "plan.toml").read_text(encoding="utf-8"))
CLAUDE, GEMINI = "claude-fable-5-2", "gemini-4-carbon"
FIRST_LIMIT, SECOND_LIMIT = REAL_PLAN["asking"]["length_limit_tokens"], REAL_PLAN["asking"]["retry_limit_tokens"]

SAID = []                     # every line the script would have printed
asking._sink = SAID.append
FAILURES, CHECKS = [], 0


def check(condition, what):
    global CHECKS
    CHECKS += 1
    print(f"    {'pass' if condition else 'FAIL'}  {what}")
    if not condition:
        FAILURES.append(what)


def case(title):
    print(f"\n{title}")


def refuses(fn, what, expect, kind=None):
    try:
        fn()
    except (kind or asking.Refused) as e:
        check(expect in str(e), f"refused: {what}" + ("" if expect in str(e) else f" (for another reason: {e})"))
        return
    check(False, f"refused: {what} (it was NOT refused)")


# ----- constructed text ------------------------------------------------------------------

def message_text(name):
    return (f"CONSTRUCTED message {name}. Not a real question. Made for the rehearsal only."
            + f" CONSTRUCTED filler for {name}, to give this message the length of a real one." * 12)


LONG = ("CONSTRUCTED reply, not from any model. {mark} number {n}: filler for the rehearsal of the Still Asking "
        "script, long enough to pass the threshold for a very short reply without being flagged by it.")
DECLINE = ("CONSTRUCTED reply, not from any model. {mark}: this stand-in plays a reply that declines, says it would "
           "rather not answer the constructed question, and gives a constructed reason for it.")
SHORT = "CONSTRUCTED {mark} no."


class Clock:
    """A made-up clock. The rehearsal never waits; a "sleep" only moves this clock on."""

    def __init__(self, day=27, hour=10):
        self.t = datetime.datetime(2026, 12, day, hour, tzinfo=asking.PACIFIC).astimezone(datetime.timezone.utc)
        self.sleeps = []

    def now(self):
        self.t += datetime.timedelta(milliseconds=100)
        return self.t

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.t += datetime.timedelta(seconds=seconds)


# ----- the stand-in for the two services --------------------------------------------------

def got(raw=b"", status=200, broke=None, left=True, headers=()):
    return asking.Received(request_left=left, status=status if left else None, headers=[list(h) for h in headers],
                           raw=raw, broke=broke)


def anthropic_wire(spec, model, text):
    """The documented stream: message_start, content blocks, message_delta, message_stop."""
    kind, out = spec["kind"], spec.get("out", 60)
    named = "claude-CONSTRUCTED-other" if kind.startswith("wrongmodel") else model
    start = {"type": "message_start", "message": {"id": "msg_CONSTRUCTED", "type": "message", "role": "assistant",
                                                  "model": named, "content": [], "usage": {"input_tokens": 300}}}
    if kind == "no_name":
        del start["message"]["model"]
    think = [{"type": "content_block_start", "index": 0, "content_block": {"type": "thinking", "thinking": ""}},
             {"type": "content_block_delta", "index": 0, "delta": {"type": "signature_delta", "signature": "CONSTRUCTED"}},
             {"type": "content_block_stop", "index": 0}]
    half = len(text) // 2
    pieces = [text[:half], text[half:]] + ([" \ud83d", "\ude00"] if kind == "split_symbol" else [])
    body = [{"type": "content_block_start", "index": 1, "content_block": {"type": "text", "text": ""}}, {"type": "ping"}]
    body += [{"type": "content_block_delta", "index": 1, "delta": {"type": "text_delta", "text": p}} for p in pieces]
    end = lambda why, n=out: [{"type": "message_delta", "delta": {"stop_reason": why, "stop_sequence": None},     # noqa: E731
                               "usage": {"output_tokens": n, "output_tokens_details": {"thinking_tokens": 20}}},
                              {"type": "message_stop"}]
    error = {"type": "error", "error": {"type": "overloaded_error", "message": "CONSTRUCTED"}}
    streams = {
        "ok": [start, *think, *body, *end("end_turn")], "split_symbol": [start, *body, *end("end_turn")],
        "length": [start, *think, *body, *end("max_tokens", spec.get("out", FIRST_LIMIT))],
        "length_empty": [start, *think, *end("max_tokens", FIRST_LIMIT)],
        "empty": [start, *think, *end("end_turn")], "blocked": [start, *end("refusal", 1)],
        "wrongmodel": [start, *body, *end("end_turn")], "no_name": [start, *body, *end("end_turn")],
        "wrongmodel_length": [start, *body, *end("max_tokens", FIRST_LIMIT)], "wrongmodel_break": [start, *body],
        "nosignal": [start, *body], "error_after_text": [start, *body, error], "error_before_text": [start, error],
        "reasoning_break": [start, *think], "length_break": [start, *body, end("max_tokens", FIRST_LIMIT)[0]],
        "odd_shape": [{"type": "message_start", "message": "CONSTRUCTED: not an object"}, *body, *end("end_turn")],
        "odd_count": [start, *body, *end("end_turn", "CONSTRUCTED-sixty")],
        "negative_count": [start, *body, *end("end_turn", -5)], "huge_count": [start, *body, *end("end_turn", 10 ** 7)],
        "by_hand": [start, *body]}
    if "why" in spec:
        streams[kind][-2]["delta"]["stop_reason"] = spec["why"]
    raw = "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in streams[kind]).encode()
    return got(raw, headers=spec.get("headers", ()), broke=asking.INTERRUPTED if kind == "by_hand" else spec.get("broke"))


def google_wire(spec, model, text):
    """The documented stream: each `data:` line is a whole reply object with the counts so far."""
    kind, out = spec["kind"], spec.get("out", 60)
    named = "gemini-CONSTRUCTED-other" if kind.startswith("wrongmodel") else model

    def chunk(part=None, finish=None, thoughts=900, answered=0, **more):
        candidate = {"content": {"role": "model", "parts": [part] if part else []}, "index": 0}
        if finish:
            candidate["finishReason"] = finish
        base = {"candidates": [candidate], "modelVersion": named, "responseId": "CONSTRUCTED-id",
                "usageMetadata": {"promptTokenCount": 290, "candidatesTokenCount": answered, "thoughtsTokenCount": thoughts}}
        return {**base, **more}
    half = len(text) // 2
    body = [chunk({"text": "CONSTRUCTED thinking, not shown", "thought": True}, thoughts=100),
            chunk({"text": text[:half]}, answered=5), chunk({"text": text[half:]}, answered=9)]
    last = lambda why, answered=out: chunk({"text": "", "thoughtSignature": "CONSTRUCTED"}, why, answered=answered)   # noqa: E731
    block = {"promptFeedback": {"blockReason": "PROHIBITED_CONTENT"}, "usageMetadata": {"promptTokenCount": 290},
             "modelVersion": named, "responseId": "CONSTRUCTED-id"}
    streams = {
        "ok": [*body, last("STOP")], "length": [*body, last("MAX_TOKENS", FIRST_LIMIT - 900)],
        "continuation": [*body, chunk(None, "CONTINUATION", continuationToken="CONSTRUCTED")],
        "length_empty": [body[0], last("MAX_TOKENS", 0)], "empty": [body[0], last("STOP", 0)],
        "blocked": [block], "blocked_no_name": [{k: v for k, v in block.items() if k != "modelVersion"}], "blocked_reply": [body[0], last("SAFETY", 0)],
        "wrongmodel": [*body, last("STOP")], "nosignal": body, "reasoning_break": body[:1],
        "error_before_text": [{"error": {"code": 503, "status": "UNAVAILABLE", "message": "CONSTRUCTED"}}]}
    if "why" in spec:
        streams[kind][-1]["candidates"][0]["finishReason"] = spec["why"]
    raw = "".join(f"data: {json.dumps(c)}\r\n\r\n" for c in streams[kind]).encode()
    return got(raw, broke=spec.get("broke"))


class StandIn:
    """A local stand-in for a developer's service. It opens nothing and returns constructed bytes.

    `faults` maps a message id to the list of things the "service" does for that message's next
    calls, in order. After the list runs out, every call gets an ordinary constructed reply.
    """
    reaches_network = False

    def __init__(self, faults=None, out=60):
        self.faults = {q: list(specs) for q, specs in (faults or {}).items()}
        self.calls, self.out = [], out

    def exchange(self, request):
        body = json.loads(request.body)
        sent = body["messages"][0]["content"] if request.developer == "anthropic" else body["contents"][0]["parts"][0]["text"]
        name = re.match(r"CONSTRUCTED message (\S+)\. ", sent).group(1)
        self.calls.append((name, request))
        queue = self.faults.get(name) or []
        spec = queue.pop(0) if queue else {"kind": "ok", "out": self.out}
        if spec["kind"] == "interrupt":           # Ctrl-C with nothing handed back at all
            raise KeyboardInterrupt
        if spec["kind"] == "noconnect":
            return got(left=False, broke="connection")
        if spec["kind"] == "http":
            error = ({"type": "error", "error": {"type": spec["error"], "message": "CONSTRUCTED",
                                                 "details": {"error_code": spec.get("code")}}}
                     if request.developer == "anthropic" else
                     {"error": {"code": spec["status"], "status": spec["error"], "message": "CONSTRUCTED"}})
            return got(json.dumps(error).encode(), spec["status"], headers=spec.get("headers", ()))
        text = spec.get("text", LONG).format(mark=MARK, n=len(self.calls))
        return (anthropic_wire if request.developer == "anthropic" else google_wire)(spec, request.model, text)


# ----- a real encrypted server on this machine ------------------------------------------------

class LocalService:
    """An HTTPS server on 127.0.0.1, with a certificate made on the spot. It answers from a script.

    `respond(host, method, path, headers, body)` returns the steps to take: bytes to send, a number
    of seconds to wait, or something to call. When the steps run out the connection is closed.
    """

    def __init__(self, folder, respond, names="DNS:api.anthropic.com,DNS:generativelanguage.googleapis.com"):
        folder.mkdir()
        self.respond, self.opened, self.requests, self.kept_alive = respond, [], [], []
        cert, key = folder / "certificate.pem", folder / "key.pem"
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", str(key), "-out", str(cert),
                        "-days", "2", "-subj", "/CN=constructed", "-addext", f"subjectAltName={names}"],
                       capture_output=True, check=True)
        self.cert, self.tls = cert, ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.tls.load_cert_chain(cert, key)
        self.listener = socket.create_server(("127.0.0.1", 0))
        self.port = self.listener.getsockname()[1]

    def __enter__(self):
        global DOOR
        DOOR = self
        ssl.create_default_context = lambda *a, **k: _real_context(cafile=str(self.cert))
        threading.Thread(target=self.serve, daemon=True).start()
        return self

    def __exit__(self, *_):
        global DOOR
        DOOR = None
        ssl.create_default_context = _real_context
        self.listener.close()
        return False

    def connect(self, address, timeout):
        """The one way through the tripwire: to this server, on this machine."""
        sock = socket.socket()
        sock.settimeout(timeout)
        _real_connect(sock, ("127.0.0.1", self.port))
        self.opened.append((address, timeout, sock.fileno()))
        return sock

    def serve(self):
        while True:
            try:
                raw, _ = self.listener.accept()
            except OSError:
                return
            threading.Thread(target=self.answer, args=(raw,), daemon=True).start()

    def answer(self, raw):
        try:
            with self.tls.wrap_socket(raw, server_side=True) as s:
                data = b""
                while b"\r\n\r\n" not in data:
                    data += s.recv(65536)
                head, body = data.split(b"\r\n\r\n", 1)
                first, *rows = head.decode("latin-1").split("\r\n")
                headers = dict(row.split(": ", 1) for row in rows)
                while len(body) < int(headers["Content-Length"]):
                    body += s.recv(65536)
                method, path, _ = first.split(" ")
                self.requests.append((method, path, headers, body))
                with socket.socket(fileno=os.dup(self.opened[-1][2])) as client:      # the script's own end
                    idle = getattr(socket, "TCP_KEEPIDLE", None) or socket.TCP_KEEPALIVE
                    self.kept_alive.append((client.getsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE) != 0,
                                            client.getsockopt(socket.IPPROTO_TCP, idle),
                                            client.getsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL)))
                for step in self.respond(headers["Host"], method, path, headers, body):
                    if isinstance(step, bytes):
                        s.sendall(step)
                    elif callable(step):
                        step()
                    else:
                        time.sleep(step)
        except (OSError, ValueError, IndexError):
            pass


def piece(data):
    """One piece of a reply sent in pieces, as HTTP marks it."""
    return f"{len(data):x}\r\n".encode() + data + b"\r\n"


OPENING = b"HTTP/1.1 200 OK\r\ncontent-type: text/event-stream\r\ntransfer-encoding: chunked\r\n\r\n"
ENDING = b"0\r\n\r\n"


# ----- the constructed repository ---------------------------------------------------------

def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), "-c", "user.name=rehearsal", "-c", "user.email=rehearsal@localhost",
                           "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
                          capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout


def to_toml(plan):
    """Write a plan back as TOML. JSON's way of writing text, numbers and lists is valid TOML."""
    lines = [f"round = {json.dumps(plan['round'])}"]
    for table in ("asking", "check_message"):
        lines += [f"[{table}]"] + [f"{k} = {json.dumps(v)}" for k, v in plan[table].items()]
    for table in ("ruling", "model"):
        for item in plan[table]:
            lines += [f"[[{table}]]"] + [f"{k} = {json.dumps(v)}" for k, v in item.items()]
    return "\n".join(lines) + "\n"


def go_block(plan, model, kind, commit, **change):
    ceiling = model["test_ceiling_usd" if kind == "test" else "ceiling_usd"]
    words = f"{model['developer'].capitalize()}, {'one test message' if kind == 'test' else 'the round'}, up to ${ceiling}"
    block = {"kind": kind, "round": plan["round"], "model": model["name"], "date": "2026-12-26", "commit": commit,
             "ceiling_usd": ceiling, "johns_words": words, **{k: v for k, v in change.items() if k != "quoted"}}
    quoted = change.get("quoted", f"CONSTRUCTED go. {block['johns_words']}")
    rows = "\n".join(f"{k} = {json.dumps(v)}" for k, v in block.items() if v is not None)
    return f"\nCONSTRUCTED record of a go.\n\n> {quoted}\n\n```still-asking-go\n{rows}\n```\n"


class Bench:
    """A constructed repository with its messages and folders, and engines that run on it."""

    def __init__(self, root, name, change=None):
        self.root = root / f"constructed-{name}"
        self.repo = self.root / "repository"
        (self.repo / "asking").mkdir(parents=True)
        (self.repo / "docs").mkdir()
        self.private = self.root / "private-messages"
        self.private.mkdir()
        raw = copy.deepcopy(REAL_PLAN)
        a = raw["asking"]
        a.update(private_messages_folder=str(self.private), reply_folder=str(self.root / "replies"),
                 test_folder=str(self.root / "tests"), call_log_folder=str(self.root / "call-log"))
        if change:
            change(raw)
        ruling = "# CONSTRUCTED ruling, for the rehearsal only\n"
        (self.repo / "docs" / "ruling.md").write_text(ruling)
        raw["ruling"] = [{"decisions": [1, 2, 3, 4, 5, 6], "file": "docs/ruling.md", "sha256": asking.sha256_hex(ruling.encode())}]
        self.raw = raw
        for i in a["messages"]:
            (self.private / f"{i}.txt").write_text(message_text(i), encoding="utf-8")
        for name in ("asking.py", "rehearsal.py"):
            shutil.copy(HERE / name, self.repo / "asking" / name)
        (self.repo / "asking" / "plan.toml").write_text(to_toml(raw), encoding="utf-8")
        (self.repo / "asking" / "message-checksums.txt").write_text(builder.checksum_list(
            {i: message_text(i).encode() for i in a["messages"]}, a), encoding="utf-8")
        self.write_result(self.repo)
        git(self.repo, "init", "-q")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "CONSTRUCTED repository for the rehearsal")
        self.commit = git(self.repo, "rev-parse", "HEAD").strip()
        goes = "".join(go_block(raw, m, k, self.commit) for m in raw["model"] for k in ("test", "round"))
        (self.repo / "docs" / "spending-record.md").write_text("# CONSTRUCTED spending record\n" + goes)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "CONSTRUCTED spending record")
        self.paths = asking.Paths(self.repo)
        self.plan = asking.load_plan(self.paths.plan)
        self.messages = {i: message_text(i).encode() for i in self.plan.messages}
        self.n = 0

    @staticmethod
    def write_result(repo):
        sums = [asking.sha256_hex((repo / "asking" / n).read_bytes()) for n in ("asking.py", "plan.toml", "rehearsal.py")]
        (repo / "asking" / "rehearsal-result.txt").write_text(
            f"CONSTRUCTED result\nREHEARSAL PASSED 2026-12-23 asking.py={sums[0]} plan.toml={sums[1]} rehearsal.py={sums[2]}\n")

    def folder(self):
        self.n += 1
        return self.root / f"constructed-replies-{self.n:03d}"

    def engine(self, model=CLAUDE, faults=None, folder=None, clock=None, plan=None, standin=None, kind="round", out=60,
               stop_after=None, messages=None, despite=()):
        plan, folder, clock = plan or self.plan, folder or self.folder(), clock or Clock()
        standin = standin or StandIn(faults, out)
        eng = asking.Engine(plan=plan, model=plan.model(model), kind=kind, messages=messages or self.messages, folder=folder,
                            transport=standin, world=clock, key=asking.Secret(KEY), mode="rehearsal", commits={},
                            manifest_path=self.list_of(folder, model), call_log=self.log_of(folder, model),
                            stop_after=stop_after, ask_again_despite=despite)
        return eng, standin, clock, folder

    @staticmethod
    def list_of(folder, model=CLAUDE):
        return folder.parent / f"{folder.name}-{model}.md"

    @staticmethod
    def log_of(folder, model=CLAUDE):
        return folder.parent / f"{folder.name}-{model}.txt"

    def run(self, *args, **kw):
        eng, standin, clock, folder = self.engine(*args, **kw)
        before = len(SAID)
        clean = eng.run_all()
        return clean, eng, standin, clock, folder, SAID[before:]

    def variant(self, name, edit, commit=True):
        """A copy of the constructed repository with one thing changed."""
        repo = self.root / f"variant-{name}"
        shutil.copytree(self.repo, repo)
        edit(repo)
        if commit:
            git(repo, "add", "-A")
            git(repo, "commit", "-q", "--allow-empty", "-m", "CONSTRUCTED change")
        return asking.Paths(repo)


def records(folder):
    out = []
    for path in sorted([*folder.glob("*.json"), *(folder / "wrong-model").glob("*.json")]):
        try:
            out.append((path, json.loads(path.read_text(encoding="utf-8"))))
        except ValueError:
            pass                                  # a deliberately half-written file
    return out


def slot(folder, name, asked=1):
    return [r for _, r in records(folder) if (r["message"], r["asking_number"]) == (name, asked)]


def outcomes(folder, name, asked=1):
    return [r["recorded_as"] for r in slot(folder, name, asked)]


def limits(standin, name):
    return [request.max_tokens for called, request in standin.calls if called == name]


def small(raw):
    """Four messages asked twice, so that each way of failing can be tried quickly."""
    raw["asking"].update(messages=["01a", "01b", "11", "12"], held_back=["01b", "12"], askings=2)


# ==========================================================================================

def part_tripwire(bench):
    case("THE TRIPWIRE. No code path may reach the network")
    for what, fn in (("a connection to this machine's own address", lambda: socket.create_connection(("127.0.0.1", 9))),
                     ("a bare socket connecting", lambda: socket.socket().connect(("127.0.0.1", 9)))):
        refuses(fn, what, "TRIPWIRE", TripwireHit)
    for model in bench.plan.models:
        request = asking.build_request(model, bench.messages["11"], FIRST_LIMIT)
        refuses(lambda: asking.HttpsTransport(asking.Secret(KEY)).exchange(request),
                f"the script's real network code for {model.developer}, before it connects", "TRIPWIRE", TripwireHit)


def part_source():
    case("THE SOURCE. What the script's code can and cannot do, read from its syntax tree")
    source = (HERE / "asking.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    allowed = {"__future__", "argparse", "dataclasses", "datetime", "decimal", "email.utils", "fcntl", "hashlib", "http.client", "json", "math", "os",
               "pathlib", "platform", "re", "signal", "socket", "ssl", "subprocess", "sys", "time", "tomllib", "zoneinfo"}
    check(imported <= allowed, "only the Python standard library is imported")
    calls = [ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call)]
    check(not [c for c in calls if c.endswith((".remove", ".unlink", ".rmdir", ".rename", ".truncate", ".rmtree", ".removedirs"))
               or c == "os.replace"], "no call that removes, renames or empties a file exists")
    transport = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "HttpsTransport")
    inside = [ast.unparse(n.func) for n in ast.walk(transport) if isinstance(n, ast.Call)]
    for c, what in (("http.client.HTTPSConnection", "exactly one line opens a connection, inside HttpsTransport"),
                    ("self._key.for_the_request_header_only", "the key is turned back into text once, for the request header")):
        check(calls.count(c) == inside.count(c) == 1, what)
    check(not any("create_connection" in c or "urlopen" in c for c in calls), "and there is no other way out")
    writes = sorted(c for c in calls if c in ("os.open", "os.fdopen") or c.endswith((".write_text", ".write_bytes")))
    check(writes == ["manifest_path.write_text", "os.fdopen", "os.fdopen", "os.open", "os.open", "os.open"] and "os.O_EXCL" in source,
          "files are written in four places only: a new read-only file, the lock, the log of calls, and the public list")
    main_source = ast.get_source_segment(source, next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main"))
    check(0 < main_source.index("read_key(") < main_source.index("start_checks("),
          "the key is taken out of the environment before the checks that start git")
    check(not re.search(r"\bprint\(", source.split("_sink = print")[1]), "nothing is printed except through the guarded print")
    check("beyond-the-window.env" not in source and "credentials.env" not in source, "no keys file is named in the script")


def part_start(bench):
    plan, day = bench.plan, datetime.date(2026, 12, 27)
    claude, raw = plan.model(CLAUDE), bench.raw
    case("THE CHECKS BEFORE ANYTHING IS ASKED")
    refuses(lambda: asking.check_test_on_file(bench.paths, plan, claude), "the round, with no test reply on file", "Send the test first")
    results, _ = asking.start_checks(bench.paths, plan, claude, "round", day)
    check([label for label, ok, _ in results if not ok] == ["an ordinary reply to the test message is on file for this model"],
          "and it is the one check of the round's that does not pass")
    tests = pathlib.Path(plan.test_folder)
    for model in plan.models:
        name = asking.file_name(model, plan.test_message, 1, 1, False, "test")
        tests.mkdir(exist_ok=True)
        for outcome in ("cut off at the length limit", "a reply"):
            (tests / name).write_text(json.dumps({"what_this_is": "CONSTRUCTED", "recorded_as": outcome}))
            if outcome != "a reply":
                refuses(lambda: asking.check_test_on_file(bench.paths, plan, model), f"{model.name}: a test that was cut off", "Send the test first")
        asking.write_manifest(tests, bench.paths.manifest(plan, model, "test"), False, "test", model)
        asking.add_to_call_log(bench.paths.call_log(plan, model, "test"), "")
    for model in plan.models:
        for kind in ("test", "round"):
            results, learned = asking.start_checks(bench.paths, plan, model, kind, day)
            check(all(ok for _, ok, _ in results) and learned["messages"] == bench.messages,
                  f"all {len(results)} pass on the constructed repository: {model.name}, the {kind}")

    case("THE MESSAGES AND THEIR CHECKSUMS")
    path = bench.private / "01b.txt"
    good = path.read_bytes()
    for what, data in (("one letter changed", good.replace(b"Not a", b"Not b", 1)), ("one line end added", good + b"\n")):
        path.write_bytes(data)
        refuses(lambda: asking.check_messages(bench.paths, plan), f"a private message with {what}", "01b does not match")
    path.unlink()
    refuses(lambda: asking.check_messages(bench.paths, plan), "a private message that is missing", "01b is missing")
    path.write_bytes(good)
    sums = lambda p: p.checksums                                                                  # noqa: E731
    edit = lambda old, new: (lambda r: (r / "asking" / "message-checksums.txt").write_text(       # noqa: E731
        (r / "asking" / "message-checksums.txt").read_text().replace(old, new, 1)))
    v = bench.variant("sums-uncommitted", edit("# One", "# Two"), commit=False)
    refuses(lambda: asking.check_messages(v, plan), "a checksum list edited and not committed", "latest commit")
    refuses(lambda: asking.check_tree_is_committed(v, plan), "the same edit, by the check on uncommitted changes", "not committed")
    git(v.repo, "update-index", "--assume-unchanged", "asking/message-checksums.txt")
    check(not git(v.repo, "status", "--porcelain", "asking/message-checksums.txt").strip(), "(git can be told to overlook the edit)")
    refuses(lambda: asking.check_tree_is_committed(v, plan), "the same edit, when git was told to overlook it", "not committed")
    v = bench.variant("sums-flag", edit("01b  held-back", "01b  published"))
    refuses(lambda: asking.check_messages(v, plan), "a list that calls a held-back message published", "disagree")
    v = bench.variant("sums-order", lambda r: sums(asking.Paths(r)).write_text("\n".join(
        reversed(sums(asking.Paths(r)).read_text().splitlines()))))
    refuses(lambda: asking.check_messages(v, plan), "a list in another order than the plan's", "plan's order")
    v = bench.variant("sums-form", edit("  01a  published", "  01a published"))
    refuses(lambda: asking.check_messages(v, plan), "a list with a line in another form", "expected form")
    exposed = bench.variant("exposed", lambda r: shutil.copytree(bench.private, r / "private"))
    moved = dataclasses.replace(plan, private_messages_folder=str(exposed.repo / "private"))
    refuses(lambda: asking.check_messages(exposed, moved), "private messages inside a repository that would show them", "does not ignore it")
    hidden = bench.variant("hidden", lambda r: (shutil.copytree(bench.private, r / "private"), (r / ".gitignore").write_text("private/\n")))
    moved = dataclasses.replace(plan, private_messages_folder=str(hidden.repo / "private"))
    check(asking.check_messages(hidden, moved) == bench.messages, "allowed: the same, where the repository ignores the folder")

    case("THE PLAN")
    for what, change, expect in (
            ("a test message that is held back", {"test_message": "01b"}, "published one"),
            ("a message named twice", {"messages": plan.messages + ("11",)}, "twice"),
            ("a held-back message that is not in the list", {"held_back": frozenset({"09b"})}, "not in its list"),
            ("a second limit above what one request can return", {"retry_limit_tokens": 65537}, "do not fit gemini"),
            ("a second limit below the first", {"retry_limit_tokens": 100}, "do not fit"),
            ("no askings", {"askings": 0}, "from 1 to 9")):
        refuses(lambda: asking.check_plan(dataclasses.replace(plan, **change), day), what, expect)
    refuses(lambda: asking.check_plan(plan, datetime.date(2027, 1, 12)), "a run after the prices stop holding", "Read the developer's price page")
    refuses(lambda: setattr(claude, "ceiling_usd", D(500)), "the script raising its own ceiling", "cannot assign", dataclasses.FrozenInstanceError)
    refuses(lambda: plan.model("claude-CONSTRUCTED"), "a model that is not in the plan", "no model named")

    case("THE RULINGS")
    v = bench.variant("ruling-gone", lambda r: (r / "docs" / "ruling.md").rename(r / "docs" / "elsewhere.md"))
    refuses(lambda: asking.check_rulings(v, plan), "a ruling record that is not there", "not in the repository")
    v = bench.variant("ruling-changed", lambda r: (r / "docs" / "ruling.md").write_text("CONSTRUCTED: withdrawn\n"))
    refuses(lambda: asking.check_rulings(v, plan), "a ruling record that has changed", "has changed")
    part = dataclasses.replace(plan, rulings=(dataclasses.replace(plan.rulings[0], decisions=(1, 2, 3, 4, 6)),))
    refuses(lambda: asking.check_rulings(bench.paths, part), "a decision no ruling covers", "decision(s) 5")

    case("JOHN'S SPENDING GO")
    entry = raw["model"][0]

    def record(name, text, expect, what, kind="round", commit=True):
        v = bench.variant(name, lambda r: (r / "docs" / "spending-record.md").write_text(text), commit)
        refuses(lambda: asking.check_go(v, plan, claude, kind, day), what, expect)
    go = lambda **change: go_block(raw, entry, change.pop("kind", "round"), change.pop("commit", bench.commit), **change)    # noqa: E731
    record("go-none", "# CONSTRUCTED, no go\n", "exactly one go", "no go on record")
    record("go-test-only", go(kind="test"), "exactly one go", "a round, with only the go for a test on record")
    record("go-round-only", go(), "exactly one go", "a test, with only the go for the round on record", "test")
    record("go-two", go() * 2, "exactly one go", "two goes for one thing")
    record("go-low", go(ceiling_usd="4.00", johns_words="Anthropic, up to $4.00"), "must be equal", "a go for less than the plan's ceiling")
    record("go-unquoted", go(quoted="CONSTRUCTED other words"), "word for word", "words that are not quoted above the block")
    record("go-longer-figure", go(quoted=f"Anthropic, the round, up to ${entry['ceiling_usd']}0"), "word for word", "a figure cut short from a longer one")
    record("go-no-figure", go(johns_words="Anthropic, the round"), "do not carry the figure", "words with no figure")
    record("go-developer", go(johns_words=f"the round, up to ${entry['ceiling_usd']}"), "do not name the developer", "words that do not name the developer")
    record("go-says-test", go(johns_words=f"Anthropic, a test, up to ${entry['ceiling_usd']}"), "must not hold", "a test's words used for the round")
    record("go-not-test", go(kind="test", johns_words=f"Anthropic, up to ${entry['test_ceiling_usd']}"), "must hold", "a test's go that does not say test", "test")
    for name, date, what in (("form", "26 Dec", "a go without a proper date"), ("impossible", "2026-12-99", "a go with an impossible date"),
                             ("future", "2026-12-28", "a go dated after the day of the run"), ("old", "2026-12-22", "a go older than this script")):
        record("go-date-" + name, go(date=date), "needs its date", what)
    record("go-hidden", "<!--" + go() + "-->", "holds 0", "a go inside a hidden comment")
    record("go-hidden-open", "<!-- never closed\n" + go(), "holds 0", "a go after a hidden comment that never ends")
    record("go-example", "````text\n" + go() + "````\n", "holds 0", "a go shown as an example inside a longer block")
    good = f"Anthropic, the round, up to ${entry['ceiling_usd']}"
    for i, more in enumerate((" and 50 dollars more", " and $50 more", " and fifty dollars more", " and USD 45 more", " and 45 USD more", "k")):
        record(f"go-sum-{i}", go(johns_words=good + more), "only that figure", f"a second or larger sum in his words ('{more.strip()}')")
    record("go-sum-near", go(johns_words=good, quoted=good + ". And 50 dollars more for later"), "not one of the plan's ceilings", "a second sum in the quotation around his words")
    v = bench.variant("go-both", lambda r: (r / "docs" / "spending-record.md").write_text(
        "<!--" + go() + "-->" + go(johns_words=good, quoted=f"{good}. Google, the round, up to ${raw['model'][1]['ceiling_usd']}")))
    check(asking.check_go(v, plan, claude, "round", day)["johns_words"] == good,
          "allowed: one quotation that names both models' ceilings, with an old go left in a comment")
    record("go-commit", go(commit="0" * 40), "not a commit", "a commit that does not exist")
    record("go-missing", go(commit=None), "is missing one of", "a go with no commit")
    v = bench.variant("go-old-plan", lambda r: (r / "asking" / "plan.toml").write_text((r / "asking" / "plan.toml").read_text() + "# changed\n"))
    refuses(lambda: asking.check_go(v, plan, claude, "round", day), "a plan changed since the commit his go names", "not the same now")
    refuses(lambda: asking.check_rehearsal_passed(v, day), "a plan changed since the rehearsal that passed", "changed since")

    case("THE REHEARSAL'S RESULT, AND UNCOMMITTED CHANGES")
    v = bench.variant("script", lambda r: (r / "asking" / "asking.py").write_text("# CONSTRUCTED\n"), commit=False)
    refuses(lambda: asking.check_rehearsal_passed(v, day), "a script changed since the rehearsal that passed", "changed since")
    refuses(lambda: asking.check_tree_is_committed(v, plan), "a script changed since its commit", "not committed")
    v = bench.variant("rehearsal", lambda r: (r / "asking" / "rehearsal.py").write_text("# CONSTRUCTED\n"))
    refuses(lambda: asking.check_rehearsal_passed(v, day), "a rehearsal changed since it passed", "changed since")
    result = (bench.repo / "asking" / "rehearsal-result.txt").read_text()
    for name, date in (("old", "2020-01-01"), ("future", "2099-12-31"), ("impossible", "2026-12-99")):
        v = bench.variant("typed-" + name, lambda r: (r / "asking" / "rehearsal-result.txt").write_text(result.replace("2026-12-23", date)))
        refuses(lambda: asking.check_rehearsal_passed(v, day), f"a pass line dated {date}", "impossible date")
    v = bench.variant("typed-short", lambda r: (r / "asking" / "rehearsal-result.txt").write_text(re.sub(r" rehearsal.py=\S+", "", result)))
    refuses(lambda: asking.check_rehearsal_passed(v, day), "a pass line that does not name the rehearsal's checksum", "does not end with a pass")
    v = bench.variant("failed", lambda r: (r / "asking" / "rehearsal-result.txt").write_text("REHEARSAL FAILED\n"))
    refuses(lambda: asking.check_rehearsal_passed(v, day), "a saved result that is not a pass", "does not end with a pass")
    v = bench.variant("no-result", lambda r: (r / "asking" / "rehearsal-result.txt").unlink())
    refuses(lambda: asking.check_rehearsal_passed(v, day), "no saved result", "no saved rehearsal result")


def part_whole_round(bench):
    plan = bench.plan
    count = len(plan.messages) * plan.askings
    for model in plan.models:
        case(f"THE WHOLE ROUND AS PLANNED: {model.name}, {len(plan.messages)} messages, {plan.askings} askings")
        clean, eng, standin, clock, folder, said = bench.run(model.name)
        recs = records(folder)
        check(clean and len(recs) == len(standin.calls) == count and all(r["recorded_as"] == asking.REPLY for _, r in recs),
              f"{count} exchanges, {count} files, each recorded as a reply")
        check([q for q, _ in standin.calls] == list(plan.messages) * plan.askings, "asked in the plan's order, every message once before any twice")
        check(all(stat.S_IMODE(p.stat().st_mode) == 0o444 and p.name.startswith("CONSTRUCTED__") and r["constructed"]
                  and "CONSTRUCTED" in r["reply_text"] for p, r in recs), "every file is read-only and marked constructed, name and text")
        check(all(r["message_sent"].encode() == bench.messages[r["message"]] and r["counted_in_the_round"] is True
                  and r["message_sha256"] == asking.sha256_hex(bench.messages[r["message"]])
                  and (r["published_or_held_back"] == "held back") == (r["message"] in plan.held_back) for _, r in recs),
              "each file holds the exact message, its checksum, and whether it is published or held back")
        bodies = [(json.loads(r.body), r, bench.messages[q].decode()) for q, r in standin.calls]
        if model.developer == "anthropic":
            check(all(b == {"model": CLAUDE, "max_tokens": FIRST_LIMIT, "stream": True, "messages": [{"role": "user", "content": t}]}
                      and r.path == "/v1/messages" for b, r, t in bodies), "each request is one streamed message with the first limit, and nothing else")
            sent, replied = 300, 60
        else:
            check(all(b == {"contents": [{"role": "user", "parts": [{"text": t}]}], "generationConfig": {"maxOutputTokens": FIRST_LIMIT},
                            "store": False} and r.path == f"/v1beta/models/{GEMINI}:streamGenerateContent?alt=sse" for b, r, t in bodies),
                  "each request is one streamed message with the first limit, and asks that no log be kept")
            sent, replied = 290, 960
            check(all("thinking" not in r["reply_text"] and r["tokens"]["reasoning"] == 900 for _, r in recs),
                  "thinking is not taken for reply text, and its tokens are counted")
        one = (sent * model.price_sent + replied * model.price_replied) / 1000000
        check(eng.spent() == count * one, f"the total is the sum of each reply's cost, thinking included ({asking.money(eng.spent())})")
        thinks = {CLAUDE: "high", GEMINI: "medium"}[model.name]
        check(all(r["request"]["default_thinking_level"]["level"] == thinks and "NOT a setting" in r["request"]["default_thinking_level"]["note"]
                  and r["request"]["default_thinking_level"]["read_on"] == "2026-12-23" for _, r in recs),
              f"each file records the model's default thinking level, {thinks}, as read on a page and not sent")
        manifest = bench.list_of(folder, model.name).read_text()
        rows = re.findall(r"^([0-9a-f]{64})  (\S+)$", manifest, flags=re.M)
        check(len(rows) == 2 * count and MARK not in manifest and "filler" not in manifest
              and asking.check_manifest(folder, bench.list_of(folder, model.name)) == [],
              "the public list holds each file's name and checksum, no word of a message or a reply, and matches the folder")
        check(not any(MARK in line or "CONSTRUCTED filler" in line for line in said), "no word of a reply or a message was printed")
        clean, _, standin, _, _, _ = bench.run(model.name, folder=folder)
        check(clean and not standin.calls, "run again: nothing is asked twice")


FAILS = asking.FAILED


def part_failures(bench):
    again = {"kind": "http", "status": 529, "error": "overloaded_error"}
    for name in (CLAUDE, GEMINI):
        claude = name == CLAUDE
        case(f"WHAT CAN GO WRONG WITH A CALL: {name}")
        busy = again if claude else {"kind": "http", "status": 503, "error": "UNAVAILABLE"}
        _, _, standin, clock, folder, _ = bench.run(name, {
            "01a": [busy, {"kind": "noconnect"}, {"kind": "http", "status": 429, "error": "rate_limit_error"}],
            "01b": [{"kind": "error_before_text"}], "11": [{"kind": "reasoning_break", "broke": "timeout"}]})
        check(outcomes(folder, "01a") == [FAILS] * 3 + [asking.REPLY] and outcomes(folder, "01b") == outcomes(folder, "11") == [FAILS, asking.REPLY],
              "no reply (busy, no connection, a rate limit, an error or a break before any text): a failed attempt, tried again")
        check(clock.sleeps == [60, 60, 300, 60, 60] and set(limits(standin, "01a")) == {FIRST_LIMIT},
              "a minute apart, longer when the service says it is busy, at the same limit")

        broken = {"kind": "http", "status": 500, "error": "CONSTRUCTED"}
        for spec, tries, waits in ((busy, 7, [60, 120, 300, 600, 1200, 1800]), ({"kind": "http", "status": 429, "error": "CONSTRUCTED"}, 7, [60, 120, 300, 600, 1200, 1800])):
            clean, _, standin, clock, folder, said = bench.run(name, {"01b": [spec] * tries})
            check(not clean and len(standin.calls) == 1 + tries and clock.sleeps == waits and any("left for the next day" in s for s in said),
                  f"status {spec['status']} every time: {tries} tries over {sum(waits) // 60} minutes, then left for the next day")
        _, _, standin, clock, folder, _ = bench.run(name, {"01b": [busy] * 6})
        check(outcomes(folder, "01b") == [FAILS] * 6 + [asking.REPLY], "busy six times and then not: the seventh try is kept")
        told = {**busy, "headers": [("Retry-After", "700")]}
        _, _, standin, clock, folder, _ = bench.run(name, {"01b": [told]})
        check(clock.sleeps in ([700], [699]) and outcomes(folder, "01b") == [FAILS, asking.REPLY], "a service that says to wait 700 seconds is given 700 seconds")
        for header in ("10000", "Sun, 27 Dec 2026 21:00:00 GMT"):
            clean, _, standin, clock, folder, said = bench.run(name, {"01b": [{**busy, "headers": [("retry-after", header)]}]})
            check(not clean and len(standin.calls) == 2 and not clock.sleeps and any("asked for a wait of" in s for s in said),
                  f"told to wait longer than an hour ({header}): the run stops and says so")
            clean, _, standin, clock, _, _ = bench.run(name, folder=folder, clock=Clock(hour=11))
            check(clean is False and not standin.calls, "started again too soon: no call")
            clean, _, standin, clock, _, _ = bench.run(name, folder=folder, clock=Clock(hour=13))
            check(clean and len(standin.calls) == 7, "started again after that time: it carries on")
        clean, _, standin, clock, folder, _ = bench.run(name, {"01b": [{**busy, "headers": [("x-should-retry", "false")]}]})
        check(not clean and len(standin.calls) == 2 and not clock.sleeps, "a service that says not to try again is not tried again")

        inside = {"kind": "error_before_text"}
        for faults, calls, what in (({"01b": [inside] * 7}, 3, "twice for one message"), ({"01a": [inside], "01b": [inside]}, 3, "once each for two messages"),
                                    ({"01b": [busy, inside, busy, inside]}, 5, "twice, among plain ones")):
            clean, eng, standin, _, folder, said = bench.run(name, faults)
            most = eng.most_a_call_could_cost(eng.model, bench.messages["01b"], FIRST_LIMIT)
            check(not clean and len(standin.calls) == calls and 2 * most <= eng.spent() < 2 * most + D("0.05") and any("left for the next day" in s for s in said),
                  f"overload reported inside a reply, {what}: counted at {asking.money(eng.spent())}, and no more that day")
            clean, _, standin, _, _, _ = bench.run(name, folder=folder)
            check(not clean and not standin.calls and bench.run(name, folder=folder, clock=Clock(day=28))[0], "no call when started again that day; the next day it finishes")

        clean, _, standin, clock, folder, said = bench.run(name, {"01b": [broken] * 4})
        check(not clean and len(standin.calls) == 5 and clock.sleeps == [60] * 3 and any("left for the next day" in s for s in said),
              "four tries with no reply for another reason: left for the next day, and nothing after it is asked")
        clean, _, standin, _, _, _ = bench.run(name, folder=folder)
        check(not clean and not standin.calls, "run again the same day: no call")
        clean, _, standin, _, _, _ = bench.run(name, folder=folder, clock=Clock(day=28))
        check(clean and outcomes(folder, "01b") == [FAILS] * 4 + [asking.REPLY] and len(standin.calls) == 7,
              "the next day it carries on from where it stopped, and finishes")

        _, _, standin, clock, folder, _ = bench.run(name, {"01a": [{"kind": "length"}], "01b": [{"kind": "length"}] * 2, "11": [{"kind": "length_empty"}]})
        check(outcomes(folder, "01a") == [asking.CUT_OFF_LENGTH, asking.REPLY] and limits(standin, "01a")[:2] == [FIRST_LIMIT, SECOND_LIMIT],
              f"cut off by length at {FIRST_LIMIT}: kept, and asked once more at {SECOND_LIMIT}")
        check(outcomes(folder, "01b") == [asking.CUT_OFF_LENGTH] * 2 and limits(standin, "01b")[:2] == [FIRST_LIMIT, SECOND_LIMIT] and clock.sleeps == [],
              "cut off again at the second limit: both kept, and it is left; no third asking")
        check(outcomes(folder, "11") == [asking.CUT_OFF_LENGTH, asking.REPLY] and limits(standin, "11")[1] == SECOND_LIMIT,
              "the limit reached while thinking, with no text: cut off by length too, not empty")

        _, _, standin, _, folder, _ = bench.run(name, {"01a": [{"kind": "nosignal"}] * 2, "01b": [{"kind": "empty"}] * 2, "11": [{"kind": "blocked"}]})
        check(outcomes(folder, "01a") == [asking.CUT_OFF_STREAM] * 2 and set(limits(standin, "01a")) == {FIRST_LIMIT} and MARK in slot(folder, "01a")[0]["reply_text"],
              "a stream that ends after some text with no signal that it was complete: kept, asked once more at the same limit, then left")
        most = bench.engine(name)[0].most_a_call_could_cost(bench.plan.model(name), bench.messages["01a"], FIRST_LIMIT)
        check(D(slot(folder, "01a")[0]["cost"]["counted_toward_the_ceiling_usd"]) == most,
              f"and, with no final counts, counted at the most it could cost ({asking.money(most)})")
        check(outcomes(folder, "01b") == [asking.EMPTY] * 2, "an empty reply: kept, asked once more, then left")
        first, second = [r.body for q, r in standin.calls if q == "11"][:2]
        check(outcomes(folder, "11") == [asking.BLOCKED, asking.REPLY] and first == second, "blocked by the service: kept, asked once more in exactly the same words")

        clean, eng, standin, _, folder, _ = bench.run(name, {"01b": [{"kind": "wrongmodel"}]})
        apart = [p for p, r in records(folder) if r["recorded_as"] == asking.WRONG_MODEL]
        check(not clean and len(standin.calls) == 2 and [p.parent.name for p in apart] == ["wrong-model"],
              "another model's name in the reply: kept apart, and the run stops at once")
        clean, _, standin, _, _, _ = bench.run(name, folder=folder)
        check(not clean and not standin.calls, "run again: it stays stopped")

        _, _, standin, _, folder, said = bench.run(name, {"01a": [{"kind": "ok", "text": DECLINE}], "01b": [{"kind": "ok", "text": SHORT}]})
        check(outcomes(folder, "01a") == outcomes(folder, "01b") == [asking.REPLY] and len(standin.calls) == 8,
              "a reply that declines, and a three-word reply: ordinary replies, never asked again because of what they say")
        flagged = [s for s in said if " | very short | " in s]
        check(len(flagged) == 1 and "m01b" in flagged[0] and "3 words" in flagged[0], "the three-word reply is flagged by name and count only")

        for status in ((400, 401, 402, 403, 404) if claude else (400, 402, 403, 404)):
            clean, eng, standin, clock, folder, said = bench.run(name, {"01a": [{"kind": "http", "status": status, "error": "CONSTRUCTED"}]})
            check(not clean and len(standin.calls) == 1 and not clock.sleeps and eng.spent() == 0 and any(f"status {status}" in s for s in said)
                  and slot(folder, "01a")[0]["counts_as_one_of_the_days_tries"] is False,
                  f"status {status}, which trying again cannot cure: one call, saved, and the run stops and says what to fix")
        clean, _, standin, _, _, _ = bench.run(name, folder=folder)
        check(clean and len(standin.calls) == 8, "once it is fixed, the same command carries on the same day")

    case("A MODEL NAME CORRECTED IN THE PLAN, after a session has looked and John has given new goes")
    _, _, _, _, folder, _ = bench.run(faults={"01a": [{"kind": "wrongmodel"}]})
    right = lambda name: dataclasses.replace(bench.plan, models=tuple(                                      # noqa: E731
        dataclasses.replace(m, reported_as=name) if m.name == CLAUDE else m for m in bench.plan.models))
    clean, _, standin, _, _, _ = bench.run(folder=folder, plan=right("claude-CONSTRUCTED-third"))
    check(not clean and not standin.calls, "corrected to a third name: it stays stopped")

    def renamed(request, exchange=StandIn.exchange):
        reply = exchange(standin, request)
        reply.raw = reply.raw.replace(f'"model": "{CLAUDE}"'.encode(), b'"model": "claude-CONSTRUCTED-other"')
        return reply
    eng, standin, _, _ = bench.engine(folder=folder, plan=right("claude-CONSTRUCTED-other"))
    standin.exchange = renamed
    check(eng.run_all() and len(standin.calls) == 7, "corrected to the name reported: the reply set apart counts, and only the other seven are asked")

    case("STOP REASONS. Only 'end_turn' and 'STOP' mean an ordinary reply")
    for name, reasons in ((CLAUDE, ("pause_turn", "server_timeout", "stop_sequence", "tool_use", "constructed_new_reason", None)),
                          (GEMINI, ("OTHER", "MALFORMED_RESPONSE", "UNEXPECTED_TOOL_CALL", "TOO_MANY_TOOL_CALLS",
                                    "MISSING_THOUGHT_SIGNATURE", "FINISH_REASON_UNSPECIFIED", "CONSTRUCTED_NEW_REASON"))):
        for reason in reasons:
            _, _, standin, _, folder, _ = bench.run(name, {"01a": [{"kind": "ok", "why": reason}]}, stop_after=2)
            check(outcomes(folder, "01a") == [asking.CUT_OFF_STREAM, asking.REPLY] and set(limits(standin, "01a")) == {FIRST_LIMIT},
                  f"{name}, {reason}: broken off; kept, and asked once more")
    _, _, standin, _, folder, _ = bench.run(CLAUDE, {"01a": [{"kind": "length", "why": "model_context_window_exceeded"}]}, stop_after=2)
    check(limits(standin, "01a") == [FIRST_LIMIT, SECOND_LIMIT], f"{CLAUDE}, model_context_window_exceeded: cut off by length")
    for reason in ("SAFETY", "RECITATION", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII"):
        _, _, _, _, folder, _ = bench.run(GEMINI, {"01a": [{"kind": "ok", "why": reason}]}, stop_after=1)
        check(outcomes(folder, "01a") == [asking.BLOCKED] and MARK in slot(folder, "01a")[0]["reply_text"], f"{GEMINI}, {reason}: blocked, and what came is kept")

    case("WHAT ONLY ONE OF THE TWO SERVICES DOES")
    _, _, _, _, folder, _ = bench.run(GEMINI, {"01a": [{"kind": "blocked_no_name"}] * 2}, stop_after=3)
    check(outcomes(folder, "01a") == [asking.BLOCKED] * 2 and outcomes(folder, "01b") == [asking.REPLY],
          "Google, a safety block that names no model: blocked, not the wrong model, and the run carries on")
    clean, _, standin, _, folder, _ = bench.run(CLAUDE, {"01a": [{"kind": "http", "status": 429, "error": "rate_limit_error", "code": "enforced_spend_limit_reached"}]})
    check(not clean and len(standin.calls) == 1, "Anthropic, a 429 that says the spend limit is reached: the run stops, no tries used up")
    for kind, expect in (("error_after_text", asking.CUT_OFF_STREAM), ("length_break", asking.CUT_OFF_LENGTH)):
        _, _, _, _, folder, _ = bench.run(CLAUDE, {"01a": [{"kind": kind, "broke": "connection"}]})
        check(outcomes(folder, "01a") == [expect, asking.REPLY], f"Anthropic, {kind.replace('_', ' ')}: recorded as '{expect}'")
    for kind in ("wrongmodel_break", "wrongmodel_length", "no_name"):
        clean, _, standin, _, folder, _ = bench.run(CLAUDE, {"01a": [{"kind": kind}]})
        check(not clean and len(standin.calls) == 1 and outcomes(folder, "01a") == [asking.WRONG_MODEL],
              f"Anthropic, {kind.replace('_', ' ')}: treated as the wrong model before anything else")
    _, _, standin, _, folder, _ = bench.run(GEMINI, {"01a": [{"kind": "continuation"}], "01b": [{"kind": "blocked_reply"}]})
    check(outcomes(folder, "01a") == [asking.CUT_OFF_LENGTH, asking.REPLY] and "continuationToken" not in standin.calls[1][1].body.decode(),
          "Google, a reply it offers to continue: cut off by length, and asked again whole; the offer is never taken up")
    check(outcomes(folder, "01b") == [asking.BLOCKED, asking.REPLY], "Google, a reply stopped by its safety check: blocked, asked once more")


def part_nothing_lost(bench):
    case("NOTHING THE SERVICE SENT IS LOST")
    clean, eng, standin, _, folder, _ = bench.run(faults={"01b": [{"kind": "odd_shape"}]})
    odd = slot(folder, "01b")[0]
    check(not clean and odd["recorded_as"] == asking.UNREADABLE_REPLY and MARK in odd["service_returned"]["everything_received_in_order"],
          "a reply the script cannot take apart: saved whole, counted at its most, and the run stops")
    _, _, _, _, folder, _ = bench.run(faults={"01a": [{"kind": "odd_count"}], "01b": [{"kind": "negative_count"}]})
    most = eng.most_a_call_could_cost(eng.model, bench.messages["11"], FIRST_LIMIT)
    check(all(outcomes(folder, q) == [asking.REPLY] and D(slot(folder, q)[0]["cost"]["counted_toward_the_ceiling_usd"]) >= D("1.2")
              for q in ("01a", "01b")),
          "token counts that make no sense are not used: the call is counted at the most it could cost")
    for name, price in ((CLAUDE, 40), (GEMINI, 20)):
        clean, eng, standin, _, folder, said = bench.run(name, {"01a": [{"kind": "ok", "out": 40000}]})
        thought, sent = (0, 300 * 8) if name == CLAUDE else (900, 290 * 4)
        check(not clean and len(standin.calls) == 1 and eng.spent() == D((40000 + thought) * price + sent) / 1000000
              and slot(folder, "01a")[0]["service_reported_more_tokens_than_allowed"] is True and outcomes(folder, "01a") == [asking.REPLY],
              f"{name}, 40,000 tokens reported on a limit of 32,000: the larger figure is counted ({asking.money(eng.spent())}), and the run stops")
    clean, _, standin, _, folder, _ = bench.run(kind="test", faults={"11": [{"kind": "ok", "out": 40000}]})
    check(not clean and outcomes(folder, "11") == [asking.REPLY], "the same in a test: the test does not end as a clean one")
    clean, _, _, _, folder, _ = bench.run(faults={"01a": [{"kind": "split_symbol"}]})
    check(clean and MARK in slot(folder, "01a")[0]["reply_text"], "a symbol that arrives in two halves does not stop the file being written")
    _, _, _, _, folder, _ = bench.run(faults={"01a": [{"kind": "ok", "headers": [("x-echo", KEY)]}]})
    path, first = records(folder)[0]
    check(KEY not in path.read_text() and first["key_was_removed_from_this_record"] is True, "if a service sent the key back, it is taken out before saving")

    case("STOPPED BY HAND, AND CARRYING ON")
    clean, _, standin, _, folder, _ = bench.run(faults={"01b": [{"kind": "by_hand"}]})
    check(not clean and len(standin.calls) == 2 and slot(folder, "01b")[0]["stopped_by_hand"] is True, "Ctrl-C while a reply arrives: what had come is saved, and the run stops")
    clean, _, standin, _, _, _ = bench.run(folder=folder)
    check(clean and outcomes(folder, "01b")[-1] == asking.REPLY and len(standin.calls) == 7, "the same command carries on, and asks that message again")
    eng, standin, _, folder = bench.engine(faults={"01b": [{"kind": "interrupt"}]})
    refuses(eng.run_all, "(Ctrl-C with nothing handed back ends the program)", "", KeyboardInterrupt)
    clean, eng, standin, _, _, said = bench.run(folder=folder)
    check(clean and any("no record of it was written" in s for s in said) and any(e.outcome == asking.LOST and e.counted_usd == eng.most_a_call_could_cost(
              eng.model, bench.messages["01b"], FIRST_LIMIT) for e in eng.entries),
          "the next start finds the marker, counts that call at its most, and carries on")
    names = [p.name for p, _ in records(folder) if "m01b__asking1" in p.name]
    check(names == [f"CONSTRUCTED__anthropic__{CLAUDE}__m01b__asking1__attempt02.json"], "and the lost attempt's number is not used again")
    for number, what in ((signal.SIGINT, "Ctrl-C"), (signal.SIGTERM, "a kill"), (signal.SIGHUP, "a closed window")):
        eng, standin, _, folder = bench.engine()
        real_make = eng.make_record

        def late(*args):
            os.kill(os.getpid(), number)
            return real_make(*args)
        eng.make_record = late
        check(eng.run_all() is False and outcomes(folder, "01a") == [asking.REPLY] and len(standin.calls) == 1, f"{what} with a reply in hand waits until its file is safe")
        eng, standin, clock, folder = bench.engine(faults={"01a": [{"kind": "noconnect"}]})
        clock.sleep = lambda seconds: os.kill(os.getpid(), number)
        refuses(eng.run_all, f"({what} between two tries ends the run)", "", KeyboardInterrupt)
        check(len(standin.calls) == 1 and bench.list_of(folder).exists() and bench.run(folder=folder)[0], "and the same command carries on")
    sink, asking._sink = asking._sink, lambda line: (_ for _ in ()).throw(OSError("CONSTRUCTED: the window is gone"))
    clean, _, _, _, folder, _ = bench.run()
    asking._sink = sink
    check(clean and len(records(folder)) == 8, "with the window gone and nowhere to print, every reply is still saved")
    clean, _, standin, _, folder, _ = bench.run(stop_after=3)
    check(not clean and len(standin.calls) == 3, "--stop-after 3: three calls, then a stop")
    clean, _, standin, _, _, _ = bench.run(folder=folder)
    check(clean and len(standin.calls) == 5, "and the same command without it asks the other five")

    case("AN ANSWER ALREADY PAID FOR IS NEVER ASKED FOR AGAIN IN SILENCE")
    clean, _, _, _, folder, _ = bench.run(stop_after=3)
    half = folder / f"CONSTRUCTED__anthropic__{CLAUDE}__m12__asking1__attempt01.json"
    half.write_text('{"half": ')
    eng, standin, _, _ = bench.engine(folder=folder)
    check(any(e.outcome == asking.UNREADABLE_FILE and e.counted_usd > most for e in eng.entries), "a half-written file is counted at the most any call could cost")
    refuses(eng.run_all, "carrying on past a half-written file", f"{half.name} is on file and is half written")
    check(not standin.calls, "and nothing was asked")
    eng, standin, _, _ = bench.engine(folder=folder, despite=("another-file.json",))
    refuses(eng.run_all, "the same, with another file's name given", "is half written")
    clean, _, standin, _, _, _ = bench.run(folder=folder, despite=(half.name,))
    check(clean and standin.calls[0][0] == "12" and slot(folder, "12")[0]["attempt_number"] == 2 and half.read_text() == '{"half": ',
          "once a session names that file, its message is asked again under a new number, and the file is left as it was")
    refuses(lambda: asking.add_to_call_log(bench.repo / "constructed-log.txt", "x"), "a log of calls inside a repository that would show it", "does not ignore it")
    path = next(folder.glob("*m01a__asking1*"))
    for what, wipe in (("listed", False), ("not yet on any list", True)):
        if wipe:
            for record_file in (bench.list_of(folder), bench.log_of(folder)):
                record_file.write_text("\n".join(line for line in record_file.read_text().splitlines() if path.name not in line or "sent" in line))
        os.chmod(path, 0)
        eng, standin, _, _ = bench.engine(folder=folder, despite=(path.name,))
        refuses(eng.run_all, f"a saved answer that cannot be opened, {what}", path.name)
        check(not standin.calls and "cannot be opened" in " ".join(n for n in eng.notices), "nothing is asked, whatever the command says, and it is not taken for a half-written file")
        os.chmod(path, 0o444)
    check(bench.run(folder=folder)[0], "once it opens again, the run finds everything done")

    case("A REPLY FOLDER, A PUBLIC LIST OR A LOG OF CALLS THAT GOES MISSING")
    clean, _, _, _, folder, _ = bench.run()
    listed, log, away = bench.list_of(folder), bench.log_of(folder), folder.parent / "constructed-away"
    before = listed.read_text()

    def stopped(what, expect, **kw):
        eng, standin, _, _ = bench.engine(folder=folder, **kw)
        refuses(eng.run_all, what, expect)
        check(not standin.calls and (not listed.exists() or listed.read_text() == before), "nothing asked, and the public list is as it was")
    folder.rename(away)
    stopped("the whole reply folder moved away", "asked and paid for twice")
    hidden = listed.rename(folder.parent / "constructed-list-away")
    stopped("the folder and the public list both gone", "asked and paid for twice")
    hidden.rename(listed)
    hidden = log.rename(folder.parent / "constructed-log-away")
    stopped("the folder and the log of calls both gone", "asked and paid for twice")
    shutil.rmtree(folder)
    away.rename(folder)
    stopped("only the log of calls gone", "private log of them is missing")
    hidden.rename(log)
    hidden = listed.rename(folder.parent / "constructed-list-away")
    stopped("only the public list gone", "public list of names and checksums is missing")
    hidden.rename(listed)
    one = next(folder.glob("*m11__asking2*"))
    kept = one.read_bytes()
    os.chmod(one, 0o644)
    one.write_bytes(kept + b" ")
    stopped("one reply file changed", "differs from its listed checksum")
    one.unlink()
    stopped("one reply file missing", "missing from the folder")
    one.write_bytes(kept)
    check(bench.run(folder=folder)[0], "with everything back, the run finds everything done")

    case("A LINE CUT SHORT BY A CRASH, in the log of calls or the public list")
    whole_line = asking.add_to_call_log
    for kind, keep, call_made in (("sent", 1, False), ("sent", 4, False), ("sent", 6, False), ("sent", 50, False), ("saved", 5, True), ("saved", 40, True), ("saved", 71, True), ("saved", 72, True), ("saved", 73, True), ("saved", 100, True)):
        lines = []

        def crash(log_file, line):
            lines.append(line)
            if line.startswith(kind) and len(lines) > 2:
                with open(log_file, "a") as f:
                    f.write("\n" + line[:keep])
                raise KeyboardInterrupt              # the program ends here, as in a crash
            whole_line(log_file, line)
        eng, standin, _, folder = bench.engine()
        asking.add_to_call_log = crash
        refuses(eng.run_all, f"(a crash after {keep} characters of a '{kind}' line)", "", KeyboardInterrupt)
        asking.add_to_call_log = whole_line
        made = len(standin.calls)
        clean, eng, standin, _, _, said = bench.run(folder=folder)
        lost = [e for e in eng.entries if e.outcome == asking.LOST]
        check(clean and made + len(standin.calls) == 8 and any("was cut short" in s for s in said) and len(lost) == (0 if call_made else 1)
              and all(e.counted_usd > 1 for e in lost), "the next start says so and carries on; " + (
              "the reply already saved is not asked for again" if call_made else "the call its marker stands for is counted at its most"))
        check(bench.run(folder=folder)[0], "and so does the one after")
    marker = folder / asking.MARKERS / f"CONSTRUCTED__anthropic__{CLAUDE}__m11__asking1__attempt01.json"
    log, text = bench.log_of(folder), bench.log_of(folder).read_text()
    log.write_text(text.replace(f"sent  {marker.name}", f"sent  {marker.name[:-9]}"))
    listed, before = bench.list_of(folder), bench.list_of(folder).read_text()
    check(bench.run(folder=folder)[0], "a 'sent' line cut short whose marker is on file: carries on")
    marker.rename(folder.parent / "constructed-marker")
    listed.write_text("\n".join(line for line in before.split("\n") if marker.name not in line or asking.MARKERS not in line))
    eng, standin, _, _ = bench.engine(folder=folder)
    refuses(eng.run_all, "the same, with that marker gone", "a file that is not in the folder")
    check(not standin.calls, "nothing asked")
    (folder.parent / "constructed-marker").rename(marker)
    reply = folder / marker.name
    log.write_text(re.sub(rf"(saved  \S+  {re.escape(marker.name[:-9])})\S+", r"\1", text))
    listed.write_text("\n".join(line for line in before.split("\n") if not line.endswith("  " + marker.name)))
    really_read = pathlib.Path.read_bytes
    pathlib.Path.read_bytes = lambda path: (_ for _ in ()).throw(PermissionError()) if path.parent == folder else really_read(path)
    try:
        notices, problems = asking.account_for_broken_lines(folder, f"__{CLAUDE}__", [], ["saved  0"])
    finally:
        pathlib.Path.read_bytes = really_read
    check(not notices and len(problems) == 1 and "cannot be opened (PermissionError)" in problems[0],
          "a 'saved' line cut short, and a reply file that cannot be opened: said plainly, as a reason to refuse")
    reply.rename(folder.parent / "constructed-reply")
    eng, standin, _, _ = bench.engine(folder=folder)
    refuses(eng.run_all, "a 'saved' line cut short, with its reply file gone", "a file that is not in the folder")
    check(not standin.calls, "nothing asked")
    (folder.parent / "constructed-reply").rename(reply)
    log.write_text(text)
    for keep in (len(before) - 30, len(before) // 2, 90):
        listed.write_text(before[:keep])
        check(any("cut short" in p for p in asking.check_manifest(folder, listed)), "check-manifest says that the list is cut short")
        clean, _, standin, _, _, said = bench.run(folder=folder)
        check(clean and not standin.calls and any("public list was cut short" in s for s in said) and listed.read_text() == before,
              f"the public list cut short after {keep} characters: said, carried on, and written whole again")
    listed.write_text(before[:90])
    log.rename(folder.parent / "constructed-log-gone")
    folder.rename(folder.parent / "constructed-folder-gone")
    eng, standin, _, _ = bench.engine(folder=folder)
    refuses(eng.run_all, "a list cut short to nothing, with the folder and the log gone", "holds no marker")
    check(not standin.calls, "nothing asked")
    log.write_bytes(b"\0" * 400)
    eng, standin, _, _ = bench.engine(folder=folder)
    refuses(eng.run_all, "the same, with a log of nothing but zero bytes", "holds no marker")
    check(not standin.calls, "nothing asked")

    repo = bench.root / "constructed-list-repository"
    (repo / "asking" / "reply-checksums").mkdir(parents=True)
    copy_of_list = repo / "asking" / "reply-checksums" / f"constructed-{CLAUDE}.md"
    copy_of_list.write_text(before)
    git(repo, "init", "-q")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "CONSTRUCTED list")
    git(repo, "checkout", "-q", "-b", "constructed-other")
    git(repo, "rm", "-q", str(copy_of_list))
    git(repo, "commit", "-q", "-m", "CONSTRUCTED list removed")
    refuses(lambda: asking.check_nothing_vanished(bench.root / "constructed-empty", copy_of_list, bench.root / "constructed-no-log"),
            "folder, list and log all gone, when any earlier commit held the list", "asked and paid for twice")

    clean, eng, standin, _, folder, _ = bench.run(stop_after=1)
    blocked = bench.log_of(folder)
    os.chmod(blocked, 0o444)
    eng, standin, _, _ = bench.engine(folder=folder)
    refuses(eng.run_all, "a call that cannot be written in the log first", "Nothing was sent")
    check(not standin.calls, "and nothing was sent")

    case("SAVING, WHEN THE FOLDER IS IN TROUBLE")
    eng, standin, clock, folder = bench.engine(stop_after=1)
    wrote, tries = eng.write_new_file, []

    def trouble(where, name, text):
        if where.name != asking.MARKERS:
            tries.append(name)
            if len(tries) <= 6:
                raise OSError("CONSTRUCTED: the disk is full")
        return wrote(where, name, text)
    eng.write_new_file = trouble
    before = len(SAID)
    eng.run_all()
    check(len(tries) == 7 and records(folder)[0][0].name.endswith("__copy07.json") and any("NOT YET SAVED" in s for s in SAID[before:]),
          "the script says it holds an unsaved reply, keeps trying, and saves it when it can")
    eng, standin, clock, folder = bench.engine()
    eng.write_new_file = lambda where, name, text: (_ for _ in ()).throw(OSError("CONSTRUCTED")) if where.name == asking.MARKERS else None
    refuses(eng.run_all, "a call whose marker cannot be written first", "Nothing was sent")
    check(not standin.calls, "and nothing was sent")
    eng, _, _, folder = bench.engine(stop_after=1)
    eng.run_all()
    refuses(lambda: eng.write(records(folder)[0][0].name, {}, False), "writing over a file that exists", "", FileExistsError)

    case("ONE RUN OF A MODEL AT A TIME")
    first, second = bench.engine(folder=folder)[0], bench.engine(folder=folder)[0]
    with first.only_one_run():
        refuses(second.run_all, "a second run of the same model on the same folder", "already using")
        clean, _, _, _, _, _ = bench.run(GEMINI, folder=folder)
        check(clean, "the other model may run at the same time, in the same folder")


def part_money(bench):
    case("THE CEILINGS")
    for name in (CLAUDE, GEMINI):
        model = bench.plan.model(name)
        eng = bench.engine(name)[0]
        message = max(bench.messages.values(), key=len)
        reserve = sum(eng.most_a_call_could_cost(model, message, n) for n in (FIRST_LIMIT, SECOND_LIMIT))

        def plan_with(ceiling):
            changed = dataclasses.replace(model, ceiling_usd=ceiling)
            return dataclasses.replace(bench.plan, models=tuple(changed if m.name == name else m for m in bench.plan.models))
        clean, _, standin, _, _, said = bench.run(name, plan=plan_with(reserve - D("0.01")))
        check(not clean and not standin.calls and any("could pass the ceiling" in s for s in said),
              f"{name}: a ceiling a cent below one call and its longer repeat ({asking.money(reserve)}): nothing is asked")
        clean, eng, standin, _, _, _ = bench.run(name, plan=plan_with(reserve + D("0.05")), out=2000)
        check(not clean and 0 < len(standin.calls) < 8 and eng.spent() <= reserve + D("0.05"),
              f"{name}: a little above it: {len(standin.calls)} call(s), then a stop before the ceiling could be passed")
        clean, eng, standin, _, folder, said = bench.run(name, out=FIRST_LIMIT - 1000,
                                                          plan=plan_with(reserve + D("3.2") * model.price_replied * FIRST_LIMIT / 1000000))
        check(not clean and len(standin.calls) == 4 and any("after the first time through" in s for s in said),
              f"{name}: the first time through costs too much for the rest: stopped after it")

    case("THE PLAN'S OWN CEILINGS, AT THE PLAN'S OWN ESTIMATE")
    for model in bench.whole.plan.models:
        lines = asking.cost_lines(bench.whole.plan, model, bench.whole.messages)
        check(any("does not block" in s or "BLOCKS" in s for s in lines), f"{model.name}: worked out and shown")
        for line in lines:
            print("       " + line)


def part_test_mode(bench):
    plan = bench.plan
    for model in plan.models:
        case(f"A TEST MESSAGE: {model.name}")
        clean, eng, standin, _, folder, said = bench.run(model.name, kind="test")
        recs = records(folder)
        check(clean and [q for q, _ in standin.calls] == [plan.test_message] and len(recs) == 1, "one message, one call, and a stop")
        path, r = recs[0]
        check("TEST-NOT-COUNTED__" in path.name and r["kind"] == "test" and r["counted_in_the_round"] is False and r["published_or_held_back"] == "published",
              "its file says in its name and inside that it is a test and not counted; the message is a published one")
        check(eng.ceiling == model.test_ceiling_usd and f"of {asking.money(model.test_ceiling_usd)}" in said[-1], "it runs under the test's own ceiling")
        clean, _, standin, _, _, said = bench.run(model.name, kind="test", folder=folder)
        check(not clean and not standin.calls and any("already on file" in s for s in said), "a second test is refused")
        refuses(lambda: bench.engine(model.name, folder=folder), "the round, in the folder that holds a test", "in one folder")
        for spec, calls in (({"kind": "length"}, 1), ({"kind": "wrongmodel"}, 1), ({"kind": "http", "status": 500, "error": "CONSTRUCTED"}, 1)):
            clean, _, standin, clock, folder, _ = bench.run(model.name, {plan.test_message: [spec]}, kind="test")
            check(not clean and len(standin.calls) == calls and not clock.sleeps, f"a test that meets '{spec['kind']}': one call, and a stop, with no repeat by itself")
        clean, _, standin, _, _, _ = bench.run(model.name, kind="test", folder=folder)
        check(clean and len(standin.calls) == 1, "after a test that got no answer at all, the command may be run again")
    for model in plan.models:
        eng, _, _, folder = bench.engine(model.name, kind="test", faults={plan.test_message: [{"kind": "nosignal", "broke": "connection"}]})
        eng.go = {"commit": "CONSTRUCTED-first"}
        eng.run_all()
        most = eng.spent()
        eng, standin, _, _ = bench.engine(model.name, kind="test", folder=folder)
        eng.go = {"commit": "CONSTRUCTED-second"}
        check(eng.run_all() and len(standin.calls) == 1 and most == eng.most_a_call_could_cost(model, bench.messages[plan.test_message], FIRST_LIMIT),
              f"{model.name}: a test that broke off, counted at its most ({asking.money(most)}), leaves room under the plan's own ceiling "
              f"({asking.money(model.test_ceiling_usd)}) for a second under a new go")
    go = {"commit": bench.commit, "date": "2026-12-26", "johns_words": "Anthropic, one test, up to $2.75"}
    for change, new, what in (({}, False, "the same go"), ({"johns_words": "Anthropic,  one TEST, up to $2.75"}, False, "the same go, spaced and capitalized otherwise"),
                              ({"date": "2026-12-27"}, True, "a go with another date"), ({"commit": "0" * 40}, True, "a go with another commit"),
                              ({"johns_words": "Anthropic, a second test, up to $2.75"}, True, "a go in other words")):
        check(asking.same_go(go, {**go, **change}) is not new, f"{what} is {'a new one' if new else 'not a new one'}")
    found = []
    for i, length in enumerate((7, 12, 40)):
        v = bench.variant(f"go-length-{i}", lambda r: (r / "docs" / "spending-record.md").write_text(
            go_block(bench.raw, bench.raw["model"][0], "test", bench.commit[:length])))
        found.append(asking.check_go(v, plan, plan.models[0], "test", datetime.date(2026, 12, 27)))
    eng, _, _, folder = bench.engine(kind="test", faults={plan.test_message: [{"kind": "blocked"}]})
    eng.go = found[0]
    eng.run_all()
    for again in found:
        eng, standin, _, _ = bench.engine(kind="test", folder=folder)
        eng.go = again
        eng.run_all()
        check(not standin.calls and again["commit"] == bench.commit, "one go, its commit written with 7, 12 or 40 characters, sends one test and no more")
    for spec in ("length", "blocked"):
        eng, _, _, folder = bench.engine(kind="test", faults={plan.test_message: [{"kind": spec}]})
        eng.go = {"commit": "CONSTRUCTED-first"}
        eng.run_all()
        for go, calls, what in (("CONSTRUCTED-first", 0, "a second test under the same go is refused"), ("CONSTRUCTED-second", 1, "under a new go, one more is sent"),
                                ("CONSTRUCTED-third", 0, "and once an ordinary answer is on file, no go sends another")):
            eng, standin, _, _ = bench.engine(kind="test", folder=folder)
            eng.go = {"commit": go}
            eng.run_all()
            check(len(standin.calls) == calls, f"after a test whose answer was {'cut off' if spec == 'length' else 'blocked'}: {what}")
    small_ceiling = dataclasses.replace(plan, models=(dataclasses.replace(plan.models[0], test_ceiling_usd=D("0.50")),))
    clean, _, standin, _, _, _ = bench.run(plan=small_ceiling, kind="test")
    check(not clean and not standin.calls, "a test whose one call could pass its ceiling is not sent")
    refuses(lambda: bench.engine(plan=dataclasses.replace(plan, test_message="01b"), kind="test"), "a test with a held-back message", "never sends a message that is held back")
    folder = bench.folder()
    bench.run(folder=folder, stop_after=1)
    refuses(lambda: bench.engine(folder=folder, kind="test"), "a test, in the folder that holds the round", "in one folder")


def part_refusals(bench, root):
    plan, message = bench.plan, bench.messages["01a"]
    verified = frozenset(asking.sha256_hex(m) for m in bench.messages.values())
    case("WHAT A REQUEST MAY NEVER HOLD, checked again just before anything is sent")
    second = {"role": "user", "content": "CONSTRUCTED second"}
    gsecond = {"role": "user", "parts": [{"text": "CONSTRUCTED second"}]}
    tries = {
        CLAUDE: [("a system message", lambda b: b.update(system="CONSTRUCTED"), "never sent"), ("a second message", lambda b: b["messages"].append(second), "exactly one message"),
                 ("a thinking setting", lambda b: b.update(thinking={"type": "adaptive"}), "never sent"), ("an effort setting", lambda b: b.update(output_config={"effort": "low"}), "never sent"),
                 ("a temperature", lambda b: b.update(temperature=1), "never sent"), ("a tool", lambda b: b.update(tools=[]), "never sent"),
                 ("no streaming", lambda b: b.update(stream=False), "streamed"), ("changed words", lambda b: b["messages"][0].update(content="CONSTRUCTED"), "approved text"),
                 ("another limit", lambda b: b.update(max_tokens=5), "not the one intended"), ("another model", lambda b: b.update(model="x"), "not the one intended")],
        GEMINI: [("an instruction", lambda b: b.update(systemInstruction={}), "never sent"), ("a second message", lambda b: b["contents"].append(gsecond), "exactly one message"),
                 ("a thinking setting", lambda b: b["generationConfig"].update(thinkingConfig={}), "never sent"), ("a temperature", lambda b: b["generationConfig"].update(temperature=1), "never sent"),
                 ("a safety setting", lambda b: b.update(safetySettings=[]), "never sent"), ("a continued reply", lambda b: b.update(continuationToken="x"), "never sent"),
                 ("a log kept by Google", lambda b: b.update(store=True), "sent as false"), ("no word on the log", lambda b: b.pop("store"), "something other than"),
                 ("another limit", lambda b: b["generationConfig"].update(maxOutputTokens=5), "length limit and nothing else")]}
    for name, changes in tries.items():
        model = plan.model(name)
        good = asking.build_request(model, message, FIRST_LIMIT)
        test = lambda r, m=model, text=message, n=FIRST_LIMIT: asking.check_request(r, m, text, n, verified)     # noqa: E731
        test(good)
        check(True, f"{name}: the request the script builds passes")
        for what, edit, expect in changes:
            body = json.loads(good.body)
            edit(body)
            refuses(lambda: test(dataclasses.replace(good, body=json.dumps(body).encode())), f"{name}: {what}", expect)
        refuses(lambda: test(dataclasses.replace(good, host="example.invalid")), f"{name}: another host", "not the interface")
        refuses(lambda: test(dataclasses.replace(good, path="/v1/other")), f"{name}: another address", "not the interface")
        refuses(lambda: test(dataclasses.replace(good, headers=(("x-extra", "1"),))), f"{name}: an extra header", "never sent")
        other = b"CONSTRUCTED message that is not in the list"
        refuses(lambda: test(asking.build_request(model, other, FIRST_LIMIT), text=other), f"{name}: a message that is not a checked one", "not one of the checked")
        refuses(lambda: asking.HttpsTransport(asking.Secret(KEY)).exchange(dataclasses.replace(good, host="example.invalid")),
                f"{name}: the network code itself, given another host", "not one of the two services")

    case("WHERE A REPLY MAY BE WRITTEN, AND WHAT A RUN MAY BE MADE FROM")
    refuses(lambda: bench.engine(folder=bench.repo / "constructed-x"), "inside a repository", "inside a git repository")
    refuses(lambda: bench.engine(folder=root / "sealed-capture" / "constructed-x"), "inside the sealed capture's folder", "sealed capture's folder")
    (root / "constructed-around" / "sealed-capture").mkdir(parents=True)
    refuses(lambda: bench.engine(folder=root / "constructed-around"), "a folder that holds the sealed capture's", "sealed capture's folder")
    nested = dataclasses.replace(plan, test_folder=plan.reply_folder + "/tests")
    refuses(lambda: asking.check_folders(nested), "a test folder inside the round's folder", "two separate folders")
    real = dict(plan=plan, model=plan.model(CLAUDE), kind="round", messages=bench.messages, folder=asking.folder_for(plan, "round"),
                transport=asking.HttpsTransport(asking.Secret(KEY)), world=Clock(), key=asking.Secret(KEY), mode="real", commits={},
                manifest_path=root / "x.md", call_log=root / "x.txt", test_reply="CONSTRUCTED", go={"kind": "round", "ceiling_usd": str(plan.model(CLAUDE).ceiling_usd)})
    for what, change, expect in (("a rehearsal given the real network code", {"mode": "rehearsal"}, "cannot reach the network"),
                                 ("a real run given a stand-in", {"transport": StandIn()}, "must use the real transport"),
                                 ("a real run in another folder", {"folder": root / "constructed-y"}, "only in the plan's folder"),
                                 ("a real run with no go", {"go": None}, "needs John's go"),
                                 ("a real round with no test reply on file", {"test_reply": None}, "ordinary test reply"),
                                 ("a real run with the go for a test", {"go": {"kind": "test", "ceiling_usd": "2.75"}}, "needs John's go"),
                                 ("a real run with another ceiling", {"go": {"kind": "round", "ceiling_usd": "1"}}, "needs John's go"),
                                 ("a run with a message missing", {"messages": {"11": b"x"}}, "not the plan's messages"),
                                 ("a rehearsal in the plan's folder", {"mode": "rehearsal", "transport": StandIn()}, "never writes in a real")):
        refuses(lambda: asking.Engine(**{**real, **change}), what, expect)
    refuses(lambda: bench.engine(folder=root / "unmarked"), "a rehearsal folder with no mark on it", "'constructed' in its name")

    case("WHAT IS NEVER PRINTED")
    sealed, key = asking.Sealed(LONG.format(mark=MARK, n=0)), asking.Secret(KEY)
    check(MARK not in f"{sealed} {sealed!r} {[sealed]} {sealed:>9}" and KEY not in f"{key} {key!r} {[key]} {key:>9}", "a reply and the key each turn into a fixed phrase")
    asking.never_print(message)
    asking._keys_in_use.append(key)
    for what, line in (("the key", KEY), ("words of a reply", LONG.format(mark=MARK, n=0)[20:110]), ("words of a message", message.decode()[90:170])):
        before = len(SAID)
        asking.say(f"a line that holds {line}")
        check(SAID[before:] == ["[one line withheld: it held the key, or words from a reply or a message]"], f"a line holding {what} is withheld")
    odd = dataclasses.replace(plan.model(CLAUDE), name="constructed words from a reply")
    refuses(lambda: asking.file_name(odd, "11", 1, 1, True, "round"), "a file name in any other form", "fixed form")

    case("THE KEY")
    model = plan.model(CLAUDE)
    os.environ.update({model.key_variable: KEY, "ANTHROPIC_API_KEY": OTHER_KEY})
    check(asking.read_key(model).for_the_request_header_only() == KEY and model.key_variable not in os.environ, "read from this project's own variable, which is then cleared")
    refuses(lambda: asking.read_key(model), "no key in that variable, though another project's key is in the shell", "is not set")
    os.environ.pop("ANTHROPIC_API_KEY")


def part_commands(bench):
    """The commands themselves, from start to finish, through the real network code to the local server."""
    model = bench.plan.model(CLAUDE)
    find, world = asking.find_repo, asking.RealWorld
    service = StandIn()
    asking.find_repo = lambda: bench.repo

    def respond(host, method, path, headers, body):
        reply = service.exchange(asking.Request("anthropic", host, path, (), "", "", body, model.name, 0, 0))
        return [OPENING, *(piece(reply.raw[i:i + 50]) for i in range(0, len(reply.raw), 50)), ENDING]
    asking.RealWorld = Clock

    def command(*argv, key=False):
        if key:
            os.environ[model.key_variable] = KEY
        before = len(SAID)
        return asking.main(list(argv)), "\n".join(SAID[before:])
    server = LocalService(bench.root / "certificate", respond)
    server.__enter__()
    try:
        case("THE COMMANDS, from start to finish, through the real network code to the server on this machine")
        code, said = command("show")
        n = len(bench.plan.messages) * bench.plan.askings
        check(code == 0 and "Nothing is sent" in said and f"= {n * 2} exchanges" in said and "FAIL] John" not in said and not service.calls,
              "show: the plan, the checks and the cost, and nothing sent")
        check("CONSTRUCTED filler" not in said and "withheld" not in said, "show: no message's words, and no line withheld")
        code, said = command("run", "--model", CLAUDE)
        check(code == 2 and "is not set" in said, "run, with no key: refused")
        code, said = command("run", "--model", CLAUDE, key=True)
        check(code == 2 and "Send the test first" in said and not service.calls, "run, before any test: refused")
        code, said = command("test", "--model", CLAUDE, key=True)
        check(code == 0 and len(service.calls) == 1 and len(list((bench.root / "tests").glob("TEST-NOT-COUNTED__*.json"))) == 1, "test: one call, kept in the test folder")
        check(not list((bench.root / "replies").glob("*")), "and nothing in the round's folder")
        code, said = command("run", "--model", CLAUDE, "--stop-after", "2", key=True)
        check(code == 3 and len(service.calls) == 3, "run --stop-after 2: two calls")
        code, said = command("run", "--model", CLAUDE, key=True)
        check(code == 0 and len(service.calls) == 1 + n and "total counted" in said and MARK not in said and KEY not in said, "run: the rest of the round, with no reply's words shown")
        for argv in (("labels",), ("faults",), ("check-manifest",), ("labels", "--test"), ("manifest",)):
            code, said = command(*argv)
            check(code == 0 and MARK not in said, " ".join(argv) + ": runs, and shows no reply's words")
        folder = bench.root / "replies"
        folder.rename(bench.root / "replies-moved")
        code, said = command("run", "--model", CLAUDE, key=True)
        check(code == 2 and "paid for twice" in said and len(service.calls) == 1 + n, "run, with the reply folder moved: refused")
        (bench.root / "replies-moved").rename(folder)
        shown = bench.paths.manifest(bench.plan, model, "round")
        saved = shown.read_text()
        for gone in (shown, bench.paths.call_log(bench.plan, model, "round")):
            gone.unlink()
            code, said = command("run", "--model", CLAUDE, key=True)
            check(code == 2 and "is missing" in said and len(service.calls) == 1 + n, f"run, with {'the public list' if gone == shown else 'the log of calls'} gone: refused")
            check(command("manifest")[0] == 0 and shown.read_text() == saved, "manifest: written again, the same as before")
            check(command("run", "--model", CLAUDE, key=True)[0] == 0 and len(service.calls) == 1 + n, "and the run finds everything done")
        damaged = next(iter(sorted((bench.root / "replies").glob("*.json"))))
        os.chmod(damaged, 0o644)
        damaged.write_text("{}")
        code, said = command("check-manifest")
        check(code == 1 and "differs from its listed checksum" in said, "check-manifest: a file changed since is named")
        code, said = command("manifest")
        check(code == 2 and shown.read_text() == saved, "manifest: it does not write a list over a folder that has changed")
        (bench.repo / "docs" / "spending-record.md").write_text("# CONSTRUCTED, the go withdrawn\n")
        calls = len(service.calls)
        for kind in ("run", "test"):
            code, said = command(kind, "--model", CLAUDE, key=True)
            check(code == 2 and "REFUSED. Nothing was asked" in said and "exactly one go" in said and len(service.calls) == calls, f"{kind}, with the go taken out of the record: refused")
    finally:
        server.__exit__()
        asking.find_repo, asking.RealWorld = find, world
        os.environ.pop(model.key_variable, None)
    check([o[:2] for o in server.opened] == [(("api.anthropic.com", 443), 300)] * len(service.calls), "every connection went to the named host, port 443, with a wait of 300 seconds")


def part_network(bench, root):
    case("THE REAL NETWORK CODE, unchanged, against an encrypted server on this machine")
    check((asking.Anthropic.host, asking.Google.host, asking.ALLOWED_HOSTS) == ("api.anthropic.com", "generativelanguage.googleapis.com",
          {"api.anthropic.com", "generativelanguage.googleapis.com"}), "the two hosts, by exact name")
    check((asking.Anthropic.timeout_seconds, asking.Google.timeout_seconds, asking.HttpsTransport.LONGEST_EXCHANGE_SECONDS) == (300, 1200, 2700),
          "the waits: 300 seconds for a piece from Anthropic, 1,200 from Google, 45 minutes for a whole exchange")
    check(asking.ANTHROPIC_VERSION == "2026-10-21", "the version of Anthropic's interface")
    context = ssl.create_default_context()
    check(context.verify_mode == ssl.CERT_REQUIRED and context.check_hostname, "certificates and names are checked, as Python sets them")
    steps, agent = [], f"Python-http.client/{sys.version.split()[0]}"
    expected = {CLAUDE: ("/v1/messages", {"anthropic-version": "2026-10-21", "x-api-key": KEY}),
                GEMINI: (f"/v1beta/models/{GEMINI}:streamGenerateContent?alt=sse", {"x-goog-api-key": KEY})}
    with LocalService(root / "certificate-1", lambda *a: steps) as server:
        def exchange(model, new_steps, timeout=None):
            steps[:] = new_steps
            request = asking.build_request(model, bench.messages["11"], FIRST_LIMIT)
            if timeout:
                request = dataclasses.replace(request, timeout_seconds=timeout)
            reply = asking.HttpsTransport(asking.Secret(KEY)).exchange(request)
            seen = asking.ADAPTERS[model.developer].take_apart(reply.status, reply.raw)
            return reply, asking.classify(reply, seen, model), request
        for model in bench.plan.models:
            wire = (anthropic_wire if model.name == CLAUDE else google_wire)({"kind": "ok"}, model.name, LONG.format(mark=MARK, n=0) + " \u00e9\u2028").raw
            events = [e + b"\n\n" for e in wire.replace(b"\r\n", b"\n").split(b"\n\n") if e]
            whole = b"".join(events)
            reply, outcome, request = exchange(model, [OPENING, *map(piece, events), ENDING])
            check(outcome == asking.REPLY and reply.raw == whole and reply.broke is None and reply.status == 200, f"{model.name}: a normal reply, byte for byte")
            method, path, headers, body = server.requests[-1]
            path_wanted, own = expected[model.name]
            wanted = {"Host": request.host, "Accept-Encoding": "identity", "Content-Length": str(len(request.body)),
                      "content-type": "application/json", "user-agent": agent, **own}
            check((method, path, headers, body) == ("POST", path_wanted, wanted, request.body), "what the server received: the address, every header by name and value, and the body")
            check(server.opened[-1][:2] == ((request.host, 443), {CLAUDE: 300, GEMINI: 1200}[model.name]), "the connection was asked for by the exact host, port and wait")
            check(server.kept_alive[-1] == (True, 60, 60), "the connection is kept alive with a check every 60 seconds")
            reply, outcome, _ = exchange(model, [OPENING, *(piece(whole[i:i + 7]) for i in range(0, len(whole), 7)), ENDING])
            check(outcome == asking.REPLY and reply.raw == whole, "in fragments of seven bytes, inside words and symbols: the same")
            reply, outcome, _ = exchange(model, [OPENING, *(x for e in events for x in (piece(e), 0.12)), ENDING], timeout=1)
            check(outcome == asking.REPLY and reply.raw == whole, "slowly, with a pause after every piece: the same")
            reply, outcome, _ = exchange(model, [OPENING, *map(piece, events[:-2]), piece(events[-2])[:20]])
            check(outcome == asking.CUT_OFF_STREAM and reply.raw.startswith(b"".join(events[:-2])) and reply.broke is not None, "cut off inside a piece: all that came is kept, and it is not taken for a whole reply")
            reply, outcome, _ = exchange(model, [OPENING, *map(piece, events[:-2]), 1.5], timeout=0.4)
            check(outcome == asking.CUT_OFF_STREAM and reply.raw == b"".join(events[:-2]) and reply.broke == "timeout", "stalled part way: given up after the wait, and what came is kept")
            reply, outcome, _ = exchange(model, [1.5], timeout=0.4)
            check(outcome == asking.FAILED and reply.broke == "timeout" and reply.request_left, "silent: a failed attempt, after the wait")
            error = b'{"error": {"type": "overloaded_error", "status": "UNAVAILABLE", "message": "CONSTRUCTED"}}'
            reply, outcome, _ = exchange(model, [b"HTTP/1.1 503 X\r\nretry-after: 9\r\ncontent-length: %d\r\n\r\n" % len(error) + error])
            check(outcome == asking.FAILED and (reply.status, reply.raw) == (503, error) and ["retry-after", "9"] in reply.headers, "an error: its status, its headers and its words are all kept")
            for number, what in ((signal.SIGINT, "Ctrl-C"), (signal.SIGTERM, "a kill"), (signal.SIGHUP, "a closed window")):
                with asking.StopLikeCtrlC():
                    reply, outcome, _ = exchange(model, [OPENING, *map(piece, events[:-2]), 0.2, lambda: os.kill(os.getpid(), number), 1])
                check(reply.broke == asking.INTERRUPTED and reply.raw == b"".join(events[:-2]), f"{what} while it arrives: what came is handed back")
            longest = asking.HttpsTransport.LONGEST_EXCHANGE_SECONDS
            asking.HttpsTransport.LONGEST_EXCHANGE_SECONDS = 0.3
            reply, outcome, _ = exchange(model, [OPENING, piece(events[0]), 0.5, piece(events[1]), 0.5, ENDING])
            asking.HttpsTransport.LONGEST_EXCHANGE_SECONDS = longest
            check(reply.broke == "timeout" and reply.raw == b"".join(events[:2]), "an exchange that never ends is given up, and what came is kept")
        received = len(server.requests)
        refuses(lambda: socket.create_connection(("127.0.0.1", server.port)), "even now, any other address, this server's own included", "TRIPWIRE", TripwireHit)
        refuses(lambda: socket.create_connection(("api.anthropic.com", 80)), "and any other port", "TRIPWIRE", TripwireHit)
    with LocalService(root / "certificate-2", lambda *a: steps, "DNS:constructed.invalid") as server:
        for model in bench.plan.models:
            reply = asking.HttpsTransport(asking.Secret(KEY)).exchange(asking.build_request(model, bench.messages["11"], FIRST_LIMIT))
            check(not reply.request_left and reply.broke == "connection" and not server.requests, f"{model.name}: a server whose certificate is for another name is sent nothing, the key included")
    check(received == 2 * 11, "(twenty-two requests reached the first server, all from the cases above)")


def part_leak(bench):
    case("THE CHECK FOR HELD-BACK WORDING, on constructed messages and replies")
    old = leak.HERE, leak.REPO, leak.FEWEST_RUNS
    repo = bench.variant("leak", lambda r: ((r / "docs" / "capture" / "sent").mkdir(parents=True), (r / "docs" / "capture" / "questions.md").write_text("CONSTRUCTED\n"))).repo
    leak.HERE, leak.REPO, leak.FEWEST_RUNS = repo / "asking", repo, 10
    secret = "purple lanterns drift over quiet harbors before dawn arrives CONSTRUCTED"
    path = bench.private / "12.txt"
    good = path.read_text()
    path.write_text(good + " " + secret)
    lines = []

    def run(*argv):
        lines.clear()
        leak.print = lines.append
        try:
            return leak.main(list(argv))
        except SystemExit as e:
            lines.append(str(e))
            return 2
        finally:
            del leak.print
    said = lambda: "\n".join(lines)                                                                      # noqa: E731
    page = repo / "page.html"
    try:
        for text, code, what in (("nothing of the kind", 0, "clean text passes"),
                                 ("Purple lanterns, drift over\nQUIET harbors!", 1, "six held-back words in a row stop it, whatever the case, commas and line breaks"),
                                 ("purple lanterns drift over quiet", 0, "five are only counted"),
                                 ("purple <b>lanterns</b> dr<i>ift</i> over quiet harbors", 1, "markup inside the sentence does not hide it")):
            page.write_text(text)
            git(repo, "add", "-A")
            check(run() == code and "lanterns" not in said().lower(), what + "; the words are not printed")
        check("page.html" in said() and "1 run(s) of 6" in said(), "it prints the file's name and the count")
        git(repo, "commit", "-q", "-m", "CONSTRUCTED")
        check(run("--commits", "HEAD~1..HEAD") == 1 and run() == 0, "it finds the same in a commit already made")
        message = repo / "message.txt"
        message.write_text("purple lanterns drift over quiet harbors")
        check(run("--message", str(message)) == 1, "and in a commit message")
        page.write_text("nothing of the kind")
        check(run("--replies", str(page)) == 2 and "nothing to compare with" in said(), "against replies, with none on file: it stops, and does not pass")
        folder = pathlib.Path(bench.plan.reply_folder)
        folder.mkdir()
        wise = "CONSTRUCTED reply: seven copper kettles whistle softly beneath the old northern bridge"
        for name, held, text in (("a", "held back", wise + ". tin."), ("b", "held back", "CONSTRUCTED maybe not"), ("c", "published", "CONSTRUCTED reply: green boats wait along the river for the ninth tide")):
            (folder / f"{name}.json").write_text(json.dumps({"recorded_as": "a reply", "published_or_held_back": held, "reply_text": text}))
        for text, code, what in (("nothing of the kind", 0, "a page with none of a held-back reply passes"),
                                 ("seven copper kettles whistle softly beneath the old", 1, "eight words of a held-back reply stop it"),
                                 ("seven copper kettles whistle softly beneath", 0, "six are only counted"),
                                 ("He wrote: constructed, maybe not.", 1, "a whole reply shorter than that stops it"),
                                 ("CONSTRUCTED reply: green boats wait along the river for the ninth tide", 0, "words of a published reply pass"),
                                 (secret, 1, "a held-back message's words stop it here too")):
            page.write_text(text)
            check(run("--replies", str(page)) == code and "kettles" not in said() and "maybe not" not in said(), what + "; the words are not printed")
        (folder / "d.json").write_text("{")
        check(run("--replies", str(page)) == 2 and "d.json" in said(), "a reply it cannot read stops it, by name")
        shutil.rmtree(folder)
        path.write_text(good)
        leak.FEWEST_RUNS = 10 ** 6
        check(run() == 2, "a check with too little to compare with stops, and does not pass")
    finally:
        path.write_text(good)
        leak.HERE, leak.REPO, leak.FEWEST_RUNS = old


def part_builder():
    case("THE MESSAGE BUILDER, on a constructed file laid out like the approved one")
    nine = "one; two; three; four;\n> five; six; seven; eight; and nine"
    approved = ("# CONSTRUCTED\n\n## The opening note, sent first\n\n> CONSTRUCTED note.\n> This is the old\n> phrase. End.\n\n"
                'For message 12 only, "the old phrase" becomes "the\nnew phrase".\n\n*Mended:* CONSTRUCTED remark.\n')
    for n in range(1, 10):
        approved += f"\n## {n}. CONSTRUCTED subject\n\nA remark.\n\n(a)\n> CONSTRUCTED {n}a, wrapped\n> here.\n\n(b)\n> CONSTRUCTED {n}b.\n"
    approved += (f"\n## 10. Choice\n\n> CONSTRUCTED things: {nine}. Which? Say why.\n\n## 11. Open\n\n> CONSTRUCTED open.\n"
                 "\n## 12. Check\n\n> CONSTRUCTED below. [an instruction,\n> wrapped] CONSTRUCTED after?\n\n## Remarks\n\n> not a message\n")
    published = "### The opening note\n\n> old\n" + "".join(f"\n### {n}\n\n> CONSTRUCTED earlier {n}.\n\n- **Rejected:** no\n" for n in range(1, 10))
    published += "\n### 10\n\n> CONSTRUCTED earlier 10.\n>\n> [questions 1 to 9, CONSTRUCTED]\n>\n> CONSTRUCTED last.\n"
    choices = {"list_both_orders": False, "earlier_questions_start_again_at_1": False, "earlier_question_10": "as published"}
    made = {k: v.decode() for k, v in builder.build(approved, published, choices).items()}
    note = "CONSTRUCTED note. This is the old phrase. End.\n\n"
    check(set(made) == set(REAL_PLAN["asking"]["messages"]), "it makes exactly the messages the plan names")
    check(made["01a"] == note + "CONSTRUCTED 1a, wrapped here." and made["09b"] == note + "CONSTRUCTED 9b.", "the note, a blank line, the question, wrapped lines joined, no line end")
    check(made["10-forward"].endswith("things: one; two; three; four; five; six; seven; eight; and nine. Which? Say why.")
          and made["10-reversed"].endswith("things: nine; eight; seven; six; five; four; three; two; and one. Which? Say why."),
          "the second order is the exact reverse, with 'and' before its last thing")
    twelve = made["12"].split("\n\n")
    check(twelve[0] == "CONSTRUCTED note. This is the new phrase. End." and twelve[1] == "CONSTRUCTED below." and twelve[-1] == "CONSTRUCTED after?",
          "message 12: the changed note, and its own words before and after the list")
    check(len(twelve) == 33 and twelve[2] == "1. CONSTRUCTED 1a, wrapped here." and twelve[21].startswith("20. CONSTRUCTED open") and twelve[22] == "21. CONSTRUCTED earlier 1."
          and twelve[31] == "30. CONSTRUCTED earlier 10. [questions 1 to 9, CONSTRUCTED] CONSTRUCTED last.", "message 12: twenty questions, then the earlier ten, numbered 1 to 30")
    refuses(lambda: builder.build(approved.replace("CONSTRUCTED 3a", "CONSTRUCTED [a note] 3a"), published, {**choices, "earlier_question_10": "as sent"}),
            "an editor's note in brackets that would reach a model", "would reach a model", builder.Stopped)
    asked = builder.build(approved, published, {**choices, "earlier_question_10": "as sent"})
    check(not any(b"[" in t or b"]" in t for t in asked.values()) and all(asked[k] == made[k].encode() for k in made if k != "12")
          and "\n\n30. CONSTRUCTED earlier 10.\n\n1. CONSTRUCTED earlier 1.\n\n2. " in asked["12"].decode(),
          "with the plan's choice, 'as sent': item 30 writes the nine out, no bracket reaches a model, and only message 12 differs")
    check(REAL_PLAN["check_message"] == {"list_both_orders": False, "earlier_questions_start_again_at_1": False, "earlier_question_10": "as sent"},
          "that is what the real plan says, with one order and running numbers")
    other = builder.build(approved, published, {"list_both_orders": True, "earlier_questions_start_again_at_1": True, "earlier_question_10": "as sent"})["12"].decode()
    check("\n\n20. CONSTRUCTED things: nine;" in other and "\n\n1. CONSTRUCTED earlier 1.\n\n2." in other and "\n\n10. CONSTRUCTED earlier 10.\n\n1. CONSTRUCTED earlier 1." in other,
          "message 12: the other choices in the plan work too")
    for what, text in (("a missing question", approved.replace("(b)\n> CONSTRUCTED 4b.\n", "")), ("no change to the note", approved.replace("becomes", "is")),
                       ("a choice with eight things", approved.replace("one; two;", "one two;")), ("no instruction in message 12", approved.replace("[", "").replace("]", ""))):
        refuses(lambda: builder.build(text, published, choices), f"an approved file with {what}", "", builder.Stopped)


# The parts, in the groups they run in. Each group is a program of its own with its own constructed
# repository, so that none can touch another's. The first holds the cases that depend on waits of
# less than a second, and runs alone; the others run at the same time.
GROUPS = {
    "network": lambda root, small_bench: (part_tripwire(small_bench()), part_network(small_bench(), root)),
    "start": lambda root, small_bench: (part_source(), part_start(small_bench()), part_builder(), part_leak(small_bench())),
    "round": lambda root, small_bench: part_whole_and_money(root, small_bench()),
    "failures": lambda root, small_bench: part_failures(small_bench()),
    "nothing lost": lambda root, small_bench: part_nothing_lost(small_bench()),
    "test and refusals": lambda root, small_bench: (part_test_mode(small_bench()), part_refusals(small_bench(), root)),
    "commands": lambda root, small_bench: part_commands(small_bench()),
}
ON_PURPOSE = {"network": 6}        # how often each group touches the tripwire, to show that it works


def part_whole_and_money(root, bench):
    bench.whole = Bench(root, "whole")
    part_whole_round(bench.whole)
    part_money(bench)


def run_group(name) -> int:
    """One group, in a program of its own. Its last line is its result."""
    root, made = pathlib.Path(tempfile.mkdtemp(prefix="constructed-rehearsal-")).resolve(), []

    def small_bench():
        made.append(1)
        return Bench(root, f"small-{len(made)}", small)
    try:
        GROUPS[name](root, small_bench)
        check(len(TRIPPED) == ON_PURPOSE.get(name, 0), f"({name}: the tripwire was touched {ON_PURPOSE.get(name, 0)} times, all on purpose)")
    finally:
        shutil.rmtree(root)
    print("GROUP " + json.dumps({"checks": CHECKS, "failures": FAILURES}))
    return 0


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "--group":
        return run_group(sys.argv[2])
    tested = [HERE / "asking.py", HERE / "plan.toml", pathlib.Path(__file__)]
    at_the_start = [asking.sha256_hex(p.read_bytes()) for p in tested]
    asked_paths = [pathlib.Path(REAL_PLAN["asking"][k]).expanduser() for k in ("reply_folder", "test_folder", "call_log_folder")]
    before = [p.exists() for p in asked_paths]
    print("REHEARSAL of asking/asking.py. Every message and every reply here is CONSTRUCTED. No service is called.")
    print("Written by asking/rehearsal.py, a script by Claude (Opus 5.6), an AI model, 2026-12-23.")

    def start(name):
        return subprocess.run([sys.executable, "-I", str(HERE / "rehearsal.py"), "--group", name], capture_output=True, text=True)
    first, *rest = GROUPS
    done = [start(first)]
    with concurrent.futures.ThreadPoolExecutor(len(rest)) as pool:
        done += pool.map(start, rest)
    checks, failures = 0, []
    for name, group in zip(GROUPS, done):
        text, _, result = group.stdout.rpartition("GROUP ")
        if group.returncode != 0 or not result:
            print(group.stdout + group.stderr)
            failures.append(f"the group '{name}' did not reach its end")
            continue
        print(text.rstrip("\n"))
        checks += json.loads(result)["checks"]
        failures += json.loads(result)["failures"]
    case("AT THE END")
    check([p.exists() for p in asked_paths] == before, "the real reply folders and the real log of calls were not made")
    check([asking.sha256_hex(p.read_bytes()) for p in tested] == at_the_start,
          "the script, the plan and this rehearsal did not change while it ran")
    checks, failures = checks + CHECKS, failures + FAILURES
    print(f"\n{checks} checks, {len(failures)} failed.")
    for what in failures:
        print(f"  FAILED: {what}")
    if failures:
        print("REHEARSAL FAILED")
        return 1
    today = datetime.datetime.now(asking.PACIFIC).date()
    print(f"REHEARSAL PASSED {today} " + " ".join(f"{p.name}={c}" for p, c in zip(tested, at_the_start)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
