# Python Methods 🐍

**Why? WHY?!**

I was bored, I'm learning Python, and honestly, I don't want to use AI for everything.

## What the hell does this do?

Not much, actually.

Python Methods is a small interactive terminal application that allows you to search for specific Python methods and get a brief explanation of what each one does.

The goal is simple: practice Python, explore its methods, and understand what they do.

## Is it useful for something a book can't do?

**[Honestly, NO.]**

But damn it, I'm learning!

## Installation

### Requirements

- Python 3.15 or newer.
- Git.
- pipx (recommended).

### Clone the repository

```bash
git clone https://github.com/The-DigitalFarmer/methods-py.git
cd methods-py
```

### Install with pipx (recommended)

Using pipx installs the application in an isolated environment and makes the `pymethod` command available directly from your terminal.

```bash
pipx install .
```

If this is your first time using pipx, make sure its executable directory is added to your PATH:

```bash
pipx ensurepath
```

Restart your terminal, then run:

```bash
pymethod
```

### Alternative: Install with pip

You can also install the application using pip:

```bash
python -m pip install .
```

If you use this method, activate the environment where you installed it before running `pymethod`.

## Usage

Run the application from your terminal:

```bash
pymethod
```

Type the method you want to search for and press Enter.

Enjoy exploring Python methods!

## Project status

- [x] Basic method search.
- [x] Interactive terminal interface using Textual.
- [x] Command-line execution.
- [ ] Expand the method catalog.
- [ ] Improve search functionality.
- [ ] Add more complex learning features.
- [ ] Explore AI integration as a Python learning guide.

**Still under development!**

---

Made with Python, curiosity, and a questionable amount of free time. 🐍