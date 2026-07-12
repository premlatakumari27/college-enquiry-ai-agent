import json
import os

_DATA_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "data",
    "collegedata.json",
)

def load_college_data() -> dict:
    """Load and return the full college knowledge base as a dict."""
    with open(_DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_college_context(sections: list[str] | None = None) -> str:
    """Return a formatted string of college data for injection into LLM prompts.

    Args:
        sections: Optional list of top-level keys to include
                  (e.g. ["admissions_and_eligibility", "academic_programs"]).
                  If None, the entire knowledge base is returned.
    """
    data = load_college_data()

    if sections:
        filtered = {k: v for k, v in data.items() if k in sections}
    else:
        filtered = data

    return json.dumps(filtered, indent=2, ensure_ascii=False)
