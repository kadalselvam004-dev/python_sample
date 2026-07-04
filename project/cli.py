import click

@click.group()
def cli():
    """Example CLI group"""
    pass

@cli.command()
@click.argument('name', default='world')
def greet(name):
    """Print a greeting"""
    print(f"Hello, {name}!")

if __name__ == '__main__':
    cli()