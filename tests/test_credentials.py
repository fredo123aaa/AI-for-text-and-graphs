import ast
import json
import re
from pathlib import Path


def test_notebook_has_no_embedded_credential_or_saved_outputs():
    notebook = json.loads((Path(__file__).parents[1] / "Lab3_Alejos_Arrieta_Fredo.ipynb").read_text())
    assignments = 0
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        assert not cell.get("outputs")
        source = "".join(cell["source"])
        assert not re.search(r"[\"'](?:[0-9a-f]{40})[\"']", source)
        # Notebook shell/magic commands are not Python syntax.
        source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith(("!", "%")))
        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "WANDB_API_KEY" for t in node.targets):
                assert not isinstance(node.value, ast.Constant)
                assert isinstance(node.value, ast.Call)
                assert ast.unparse(node.value) == "os.environ.get('WANDB_API_KEY')"
                assignments += 1
    assert assignments == 2
