import typer

app = typer.Typer(help="FlowBook research CLI", no_args_is_help=True)


@app.callback()
def main() -> None:
    """FlowBook research CLI."""


@app.command()
def version() -> None:
    """Print the installed FlowBook version."""
    from flowbook import __version__

    typer.echo(__version__)


if __name__ == "__main__":
    app()
