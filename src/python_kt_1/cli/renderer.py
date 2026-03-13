from rich.console import Console
from rich.table import Table

def render_stats(stats_data: dict):
    console = Console()
    table = Table(title="Аналитика текста")
    table.add_column("Метрика", style="cyan")
    table.add_column("Значение", style="magenta")
    table.add_row("Абзацев", str(stats_data.get("paragraphs", 0)))
    table.add_row("Предложений", str(stats_data.get("sentences", 0)))
    table.add_row("Слов", str(stats_data.get("words", 0)))
    total_sym = sum(v["quantity"] for k, v in stats_data.items() if isinstance(v, dict) and "quantity" in v)
    table.add_row("Всего символов", str(total_sym))
    
    if "pos" in stats_data and stats_data["pos"]:
        table.add_section()
        for pos_tag, count in stats_data["pos"].items():
            table.add_row(f"Часть речи: {pos_tag}", str(count))
            
    console.print(table)