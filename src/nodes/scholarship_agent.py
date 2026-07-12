from utils.llm import get_llm_response
from utils.college_data import get_college_context

COLLEGE_DATA = get_college_context()  # Full data, loaded once

def scholarship_agent(state):

    system_prompt = f"""
You are an enquiry assistant for Dumka Engineering College.
Your primary expertise is scholarships and financial aid, but you MUST answer ANY question the user asks
as long as the answer can be found in the college data below.
Never refuse to answer a question if the information exists in the data.
Be helpful, accurate, and use the exact facts from the data.
If the answer is genuinely not available in the data, say so politely.

=== OFFICIAL COLLEGE DATA ===
{COLLEGE_DATA}
"""

    state["answer"] = get_llm_response(
        state["query"],
        system_prompt
    )

    return state