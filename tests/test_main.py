import pytest
from typer.testing import CliRunner
from my_cli.main import app

runner = CliRunner()

def test_app_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "my-cli version" in result.stdout

def test_app_no_args():
    result = runner.invoke(app)
    assert result.exit_code == 0
    assert "Welcome" in result.stdout

def test_sample_hello():
    result = runner.invoke(app, ["sample", "hello", "--name", "pytest"])
    assert result.exit_code == 0
    assert "Hello" in result.stdout
    assert "pytest" in result.stdout

def test_sample_info():
    result = runner.invoke(app, ["sample", "info"])
    assert result.exit_code == 0
    assert "Scaffold Information" in result.stdout
    assert "uv" in result.stdout
