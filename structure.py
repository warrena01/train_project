import os
import sys

# =========================================================
# SAFETY: FORCE UTF-8 OUTPUT (prevents charcode errors)
# =========================================================
sys.stdout.reconfigure(encoding="utf-8")


# =========================================================
# PROJECT STRUCTURE
# =========================================================
# Each folder is separated by responsibility:
# - ingestion: gets live data (STOMP)
# - processing: cleans + enriches data
# - core: stores live system state
# - api: exposes data to frontend
# - utils: helper functions
# =========================================================

PROJECT_STRUCTURE = {
    "app": {
        "__init__.py": "",
        "main.py": "# entry point - wires system together",
        "config.py": "# configuration settings (API keys, constants)",

        "ingestion": {
            "__init__.py": "",
            "stomp_client.py": "# connects to Network Rail STOMP feed",
            "listener.py": "# manages flow: receive -> parse -> enrich -> update"
        },

        "processing": {
            "__init__.py": "",
            "parser.py": "# converts raw XML into structured data",
            "enricher.py": "# adds coordinates and reference data"
        },

        "core": {
            "__init__.py": "",
            "tracker.py": "# stores live train state in memory",
            "models.py": "# data models for trains and events"
        },

        "data": {
            "__init__.py": "",
            "reference_loader.py": "# loads CORPUS and NaPTAN lookup tables"
        },

        "api": {
            "__init__.py": "",
            "routes.py": "# REST API endpoints (/trains)",
            "websocket.py": "# real-time streaming endpoint"
        },

        "utils": {
            "__init__.py": "",
            "time.py": "# time helpers and cleanup utilities"
        }
    },

    "data_files": {
        "corpus.csv": "",
        "naptan.csv": ""
    }
}


# =========================================================
# DIRECTORY CREATION FUNCTION
# =========================================================
def create_structure(base_path, structure):
    """
    Recursively creates folders and files.

    WHY THIS EXISTS:
    - avoids manual folder setup
    - ensures consistent architecture
    - makes project reproducible anywhere
    """

    for name, content in structure.items():
        path = os.path.join(base_path, name)

        # If dictionary -> folder
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)

        # Otherwise -> file
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


# =========================================================
# MAIN EXECUTION
# =========================================================
if __name__ == "__main__":

    # CHANGE THIS to your repo location
    base_dir = r"C:\Projects\train_project"

    print("Creating project structure at:")
    print(base_dir)

    # ensure base folder exists
    os.makedirs(base_dir, exist_ok=True)

    # build full structure
    create_structure(base_dir, PROJECT_STRUCTURE)

    print("Done. Project structure created successfully.")