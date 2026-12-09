from rich.console import Console

# виводим стилізований рядок через бібліотеку rich
def test_rich():
    console = Console()
    # показуєм синій жирний текст
    console.print("[bold blue]rich синій жирний текст[/bold blue]")
