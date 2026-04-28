"""Core functionality for outdated dependency checker."""

import subprocess
import sys
from typing import List, Dict, Any


class OutdatedChecker:
    """Check for outdated Python packages in the current environment."""

    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def check_outdated(self) -> List[Dict[str, Any]]:
        """
        Run pip list --outdated --format=json and return parsed results.

        Returns:
            List of dictionaries with package information.
        """
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "list", "--outdated", "--format=json"],
                capture_output=True,
                text=True,
                timeout=self.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError("pip list command timed out")
        except FileNotFoundError:
            raise RuntimeError("pip not found; ensure Python and pip are installed")

        if result.returncode != 0:
            raise RuntimeError(f"pip list failed: {result.stderr}")

        import json

        try:
            outdated = json.loads(result.stdout)
        except json.JSONDecodeError as e:
            raise RuntimeError(f"Failed to parse pip output: {e}")

        return outdated

    def get_outdated_summary(self) -> str:
        """
        Get a human-readable summary of outdated packages.

        Returns:
            Formatted string summarizing outdated packages.
        """
        outdated = self.check_outdated()
        if not outdated:
            return "All packages are up to date!"

        lines = [f"Found {len(outdated)} outdated package(s):"]
        for pkg in outdated:
            name = pkg.get("name", "unknown")
            current = pkg.get("current_version", "???")
            latest = pkg.get("latest_version", "???")
            lines.append(f"  {name}: {current} -> {latest}")
        return "\n".join(lines)


def main() -> None:
    """CLI entry point."""
    checker = OutdatedChecker()
    try:
        print(checker.get_outdated_summary())
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()