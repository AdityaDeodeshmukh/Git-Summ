import typer

app = typer.Typer(help="Generate summaries and commits using LLMS")


@app.command("commit")
def generate_commit():
    """
    Automatically generate commits
    """
    typer.echo("Hello to generate commit")
