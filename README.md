# outdated-checker

A simple tool to check for outdated Python dependencies in your current environment.

## Installation

```bash
pip install outdated-checker
```

## Usage

Run the command:

```bash
outdated-checker
```

Example output:

```
Found 2 outdated package(s):
  requests: 2.25.1 -> 2.28.0
  numpy: 1.21.0 -> 1.22.0
```

If all packages are up to date:

```
All packages are up to date!
```

## License

MIT