"""Read-only local index for fictional connector metadata, not certification."""
import argparse
import copy
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parent / "schema" / "connector.schema.json"

class Registry:
    def __init__(self, entries):
        validator = Draft202012Validator(json.loads(SCHEMA.read_text()))
        self._entries = {}
        for entry in entries:
            if not validator.is_valid(entry):
                raise ValueError("Invalid fictional connector metadata")
            key = (entry["connector_id"], entry["version"])
            if key in self._entries:
                raise ValueError("Duplicate connector ID and version")
            self._entries[key] = copy.deepcopy(entry)

    def find(self, capability):
        return [copy.deepcopy(entry) for _, entry in sorted(self._entries.items())
                if entry["status"] == "simulation-tested"
                and capability in entry["capabilities"]]

    def get(self, connector_id, version):
        entry = self._entries.get((connector_id, version))
        return copy.deepcopy(entry) if entry is not None else None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", nargs="+", type=Path)
    parser.add_argument("--capability", default="read-status")
    args = parser.parse_args()
    try:
        index = Registry([json.loads(p.read_text()) for p in args.entries])
        print(json.dumps(index.find(args.capability), indent=2))
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
if __name__ == "__main__":
    sys.exit(main())
