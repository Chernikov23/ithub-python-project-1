import typer
import json
import pathlib
import sys
from python_kt_1 import use_cases
from .renderer import render_stats

app = typer.Typer()

@app.command(name="stats")
def stats_cli(
    filepath: pathlib.Path = typer.Argument(..., exists=True),
    output: pathlib.Path = typer.Option(None, "--output"),
    pos: bool = typer.Option(False, "--pos")
):
    text = filepath.read_text(encoding='utf-8')
    results = use_cases.stats(text, pos) if pos else use_cases.stats(text)
        
    if output:
        with output.open('w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=4)
            f.flush() 
    else:
        render_stats(results)

@app.command(name="search")
def search_cli(
    query: str, 
    filepath: pathlib.Path = typer.Argument(..., exists=True), 
    regex: bool = typer.Option(False, "--regex")
):
    results = use_cases.search(query, filepath, regex)
    sys.stdout.write(str(results) + "\n")
    sys.stdout.flush()

@app.command(name="top-words")
def top_words_cli(
    filepath: pathlib.Path = typer.Argument(..., exists=True),
    limit: int = typer.Option(10, "--limit"),
    lemmatization: bool = typer.Option(False, "--lemmatization"),
    stemming: bool = typer.Option(False, "--stemming"),
    pos_filter: str = typer.Option(None, "--pos-filter", help="Список POS через запятую, например: NOUN,VERB")
):
    text = filepath.read_text(encoding='utf-8')
    relevant_pos = [p.strip().upper() for p in pos_filter.split(",")] if pos_filter else None
    results = use_cases.get_top_words(
        text, 
        limit=limit, 
        use_lemmas=lemmatization, 
        use_stemming=stemming,
        relevant_pos=relevant_pos
    )
    
    for word, count in results:
        typer.echo(f"{word}: {count}")

if __name__ == "__main__":
    app()