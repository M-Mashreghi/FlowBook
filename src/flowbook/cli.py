import typer

app = typer.Typer(help="FlowBook research CLI")


@app.command()
def version() -> None:
    from flowbook import __version__

    typer.echo(__version__)


if __name__ == "__main__":
    app()
