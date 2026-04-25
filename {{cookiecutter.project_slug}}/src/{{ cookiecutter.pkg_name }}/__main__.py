import click
from deps_parsable import document_proxy, storage_proxy, unifier_proxy
from deps_parsable.messaging import run_message_dispatcher

from {{ cookiecutter.pkg_name }}.document_parser import DocumentParser


@click.command()
def dispatch():
    click.secho("Connection to the queue ...", fg="yellow", bg="black", blink=True, reverse=True)
    parser = DocumentParser(unifier=unifier_proxy(), storage=storage_proxy(), document=document_proxy())
    run_message_dispatcher(parser)


if __name__ == "__main__":
    dispatch()
