from typer.testing import CliRunner

import flowbook
from flowbook.cli import app

runner = CliRunner()


def test_version_subcommand_prints_package_version() -> None:
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    assert result.stdout.strip() == flowbook.__version__


def test_unknown_subcommand_is_rejected() -> None:
    # A single-command Typer app silently collapses into its only command; the
    # explicit callback keeps `version` a real subcommand, so typos must fail.
    result = runner.invoke(app, ["verison"])

    assert result.exit_code != 0
