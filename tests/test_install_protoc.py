import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

def test_unzip_uses_overwrite_flag():
    script = REPO_ROOT / "scripts" / "install_protoc.sh"
    content = script.read_text()
    assert "unzip -o ${filename}" in content, (
        "install_protoc.sh must call unzip with -o to avoid interactive prompts"
    )
