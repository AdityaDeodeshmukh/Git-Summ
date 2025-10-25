import typer

from git_summ.commands import generate, help

app = typer.Typer(help="GitSumm CLI — summarize and generate commit messages intelligently.")

# Register subcommands
app.add_typer(generate.app, name="generate")
app.add_typer(help.app, name="help")

if __name__ == "__main__":
    app()
