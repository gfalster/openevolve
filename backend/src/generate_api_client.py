import json
import os
import subprocess
from fastapi.openapi.utils import get_openapi
from backend.src.main import app

def generate_openapi_spec():
    """Generates the openapi.json specification."""
    print("Generating OpenAPI specification...")
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        openapi_version=app.openapi_version,
        description=app.description,
        routes=app.routes,
    )
    # The spec will be created in the root of the project
    with open("openapi.json", "w") as f:
        json.dump(openapi_schema, f)
    print("OpenAPI specification generated successfully at openapi.json")

def generate_typescript_client():
    """Generates the TypeScript client from the openapi.json specification."""
    print("Generating TypeScript client...")
    # The output path for the generated client.
    # It will be placed in the frontend's src directory.
    output_path = "frontend/src/client"

    # Ensure the output directory exists
    os.makedirs(output_path, exist_ok=True)

    command = [
        "datamodel-codegen",
        "--input", "openapi.json",
        "--output", output_path,
        "--output-fmt", "ts",
    ]

    try:
        subprocess.run(command, check=True)
        print(f"TypeScript client generated successfully at {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error generating TypeScript client: {e}")
        exit(1)

if __name__ == "__main__":
    generate_openapi_spec()
    generate_typescript_client()
