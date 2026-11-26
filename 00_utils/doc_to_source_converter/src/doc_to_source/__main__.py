"""Module entrypoint for `python -m doc_to_source`."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
