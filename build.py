"""Build a self-contained skill, mobile text and zip from the reviewed sources."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse
import tempfile
from shutil import copytree

SKILL = Path(__file__).resolve().parent / "bot-designer"


def build(output: Path):
    # Allowlist prevents accidentally including private samples in the portable kit.
    files = {name: (SKILL / name).read_bytes() for name in (
        "SKILL.md", "agents/openai.yaml", "references/orca.md", "references/pocket.txt",
        "references/creator.md", "references/learning.md",
        "references/examples.md", "scripts/shortlist.py"
    )}
    files["LICENSE"] = (SKILL.parent / "LICENSE").read_bytes()
    if output.exists():
        raise FileExistsError(f"保留已有版本，请指定新目录 {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        stage = Path(temp) / "kit"
        stage.mkdir()
        archive = stage / "bot-designer.zip"
        with ZipFile(archive, "x", compression=ZIP_DEFLATED) as z:
            for name, data in files.items():
                path = stage / "bot-designer" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                z.writestr("bot-designer/" + name, data)
        with ZipFile(archive) as z:
            if z.testzip() or any(z.read("bot-designer/" + k) != v for k,v in files.items()):
                raise ValueError("归档校验失败")
        (stage / "手机通用版.txt").write_bytes(files["references/pocket.txt"])
        (stage / "自媒体创作者底稿.md").write_bytes(files["references/creator.md"])
        copytree(stage, output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="新的交付目录")
    build(parser.parse_args().output)
