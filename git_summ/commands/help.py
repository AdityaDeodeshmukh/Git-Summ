# git-summ/commands/help.py
import importlib
import pkgutil

import typer

import git_summ.commands as commands_pkg

app = typer.Typer(help="Show information about git-summ commands and usage.")


@app.command("list")
def list_commands():
    """
    Automatically list all available commands under git-summ.commands.
    """
    typer.echo("git-summ CLI — available commands:\n")

    # Iterate through all modules in the commands package
    for module_info in pkgutil.iter_modules(commands_pkg.__path__):
        name = module_info.name

        # Skip special or internal modules
        if name.startswith("_") or name in ("help",):
            continue

        # Import the module to access its Typer app if needed
        mod = importlib.import_module(f"git_summ.commands.{name}")
        desc = getattr(mod.app, "info", None)
        help_text = getattr(desc, "help", "") if desc else ""

        typer.echo(f"  git-summ {name:<10} {help_text}")

    typer.echo("\nUse 'git-summ <command> --help' for details on a specific command.")


@app.command("about")
def about():
    """
    Show general information about the tool.
    """
    typer.echo(
        """
git-summ — AI-assisted Git helper
------------------------------------------------------
A lightweight LLM powererd CLI helper for git.
"""
    )


if __name__ == "__main__":
    app()
