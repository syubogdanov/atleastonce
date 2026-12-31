# atleastonce

[![PyPI Version][shields/pypi/version]][pypi/homepage]
[![PyPI Downloads][shields/pypi/downloads]][pypi/homepage]
[![License][shields/pypi/license]][github/atleastonce/license]
[![Python Version][shields/python/version]][pypi/homepage]
[![Documentation][shields/readthedocs]][docs/atleastonce]
[![Typing][shields/typing]][pypi/homepage]

> [!WARNING]
> The library is in the pre-alpha stage. Bugs may exist!

## Installation

### pip

This project can be installed using `pip`:

```shell
$ pip install atleastonce
```

### poetry

This project can be installed using `poetry`:

```shell
$ poetry add atleastonce
```

### uv

This project can be installed using `uv`:

```shell
$ uv add atleastonce
```

## Usage

### Basic

#### Router & Routes

First, create a *router*. It is a registry for *routes*. Simply put, a *route* is a task.

```python
from atleastonce import Router

router = Router(name="router")

@router.route(name="task")
async def hello_world(who: str = "World") -> None:
    print(f"Hello, {who}!")
```

#### Transport

Next, create a *transport*. It manages *PostgreSQL* resources: connections, cursors, etc.

```python
from atleastonce import Transport

transport = Transport(
    username="postgres",
    password="postgres",
    sockets=["localhost:5432"],
    database="postgres",
)
```

> [!TIP]
> Reuse the *transport* whenever possible. This avoids unnecessary overhead.

#### Producer

To enqueue tasks, create a *producer*.

```python
from atleastonce import Producer

producer = Producer(transport)

await producer.produce(name="task", kwargs={"who": "atleastonce"})
```

#### Worker

To execute tasks, create a *worker*.

```python
from atleastonce import Worker

worker = Worker(transport, routers=[router])
```

Then start the *worker* with the command:

```shell
$ atleastonce path/to/module.py:worker
INFO: Uvicorn running on http://127.0.0.1:59999 (Press CTRL+C to quit)
...
```

### Advanced

...

## License

MIT License, Copyright (c) 2026 Sergei Bogdanov. See [LICENSE][github/atleastonce/license] file.

[docs/atleastonce]: https://atleastonce.readthedocs.io/
[github/atleastonce/license]: https://github.com/syubogdanov/atleastonce/tree/main/LICENSE
[pypi/homepage]: https://pypi.org/project/atleastonce/
[shields/pypi/downloads]: https://img.shields.io/pypi/dm/atleastonce.svg?color=green
[shields/pypi/license]: https://img.shields.io/pypi/l/atleastonce.svg?color=green
[shields/pypi/version]: https://img.shields.io/pypi/v/atleastonce.svg?color=green
[shields/python/version]: https://img.shields.io/pypi/pyversions/atleastonce.svg?color=green
[shields/readthedocs]: https://img.shields.io/readthedocs/atleastonce?style=flat&color=green
[shields/typing]: https://img.shields.io/pypi/types/atleastonce?style=flat&color=green
