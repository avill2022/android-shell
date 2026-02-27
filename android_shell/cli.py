import typer
from pathlib import Path
from android_shell.core.cloner import clone_project
from android_shell.core.detector import detect_gradle_type
from android_shell.core.package_refactor import refactor_package
from android_shell.core.firebase_editor import update_firebase
from android_shell.core.cleaner import clean_project
from android_shell.core.validator import validate_project

app = typer.Typer(help="Android Shell Generator")

@app.command()
def version():
    typer.echo("Android Shell v1.0.0")


@app.command()
def generate(
    template: Path = typer.Option(..., exists=True),
    output: Path = typer.Option(...),
    package: str = typer.Option(...),
    name: str = typer.Option(...)
):
    typer.echo("Cloning project...")
    clone_project(template, output)

    typer.echo("Detecting Gradle type...")
    gradle_type = detect_gradle_type(output)

    typer.echo("Refactoring package...")
    old_package = refactor_package(output, package, gradle_type)

    typer.echo("Updating Firebase...")
    update_firebase(output, package)

    typer.echo("Cleaning build artifacts...")
    clean_project(output)

    typer.echo("Validating project...")
    validate_project(output)

    typer.echo("✅ Project ready to open!")

if __name__ == "__main__":
    app()
