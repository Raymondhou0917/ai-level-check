#!/usr/bin/env python3
"""2026-12 紀錄格式：codex exec 分流、Claude Code 子代理目錄、Antigravity 新工具名（#6）。"""
import datetime as dt
import json
import pathlib
import runpy
import tempfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
C = runpy.run_path(str(ROOT / "scripts" / "collect.py"), run_name="collect_test")


def check_codex():
    classify = C["classify_codex"]
    exec_meta = {"originator": "codex_exec", "thread_source": "user", "source": "exec"}
    assert classify(exec_meta) == "automation", classify(exec_meta)
    sdk_meta = {"originator": "codex_sdk_ts", "thread_source": "user"}
    assert classify(sdk_meta) == "automation", classify(sdk_meta)
    desktop = {"originator": "Codex Desktop", "thread_source": "user", "source": "vscode"}
    assert classify(desktop) == "human", classify(desktop)
    sub = {"originator": "Codex Desktop", "thread_source": "subagent",
           "source": {"subagent": {"thread_spawn": {"depth": 1}}}}
    assert classify(sub) == "subagent", classify(sub)


def write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
                    encoding="utf-8")


def turn(text, sidechain=False):
    return [
        {"type": "user", "timestamp": "2026-12-01T12:00:00+08:00", "entrypoint": "cli",
         "isSidechain": sidechain, "message": {"content": text}},
        {"type": "assistant", "timestamp": "2026-12-01T12:00:05+08:00",
         "isSidechain": sidechain, "message": {"content": "ok"}},
    ]


def check_claude_subagents():
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        proj = root / "projects" / "fixture"
        write_jsonl(proj / "main.jsonl", turn("主對話"))
        write_jsonl(proj / "main" / "subagents" / "agent-a1.jsonl", turn("子代理一", True))
        write_jsonl(proj / "subagents" / "agent-a2.jsonl", turn("子代理二", True))
        write_jsonl(proj / "main" / "subagents" / "workflows" / "wf_1" / "agent-a3.jsonl",
                    turn("子代理三", True))
        # 沒有 isSidechain 旗標也要靠目錄認出是子代理
        write_jsonl(proj / "main" / "subagents" / "agent-a4.jsonl", turn("子代理四"))
        since = dt.datetime(2026, 11, 30, tzinfo=dt.timezone.utc)
        until = dt.datetime(2026, 12, 2, tzinfo=dt.timezone.utc)
        sessions = C["load_claude_code"](str(root), since, until)
        kinds = sorted((s.id, s.kind) for s in sessions)
        assert kinds == [
            ("agent-a1", "subagent"), ("agent-a2", "subagent"),
            ("agent-a3", "subagent"), ("agent-a4", "subagent"), ("main", "human"),
        ], kinds


def check_antigravity_names():
    tools = C["AGY_TOOLS"]
    for name in ("read_file", "write_file", "edit_file", "invoke_subagent"):
        assert name in tools, name
    assert "invoke_subagent" in C["DELEGATE_TOOLS"]
    # step_type 132 與 15 內容重複，不可兩個都算
    assert 132 not in C["AGY_TOOL_STEPS"]


def main():
    check_codex()
    check_claude_subagents()
    check_antigravity_names()
    print("ok")


if __name__ == "__main__":
    main()
