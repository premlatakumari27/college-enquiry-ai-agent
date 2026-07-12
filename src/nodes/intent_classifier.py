from utils.llm import get_llm_response

def intent_classifier(state):

    prompt = f"""
You are the intent classifier for Dumka Engineering College's enquiry system.
Classify the user's query into ONLY one category:

- admission (admission process, eligibility, entrance exams, seats, quotas, how to apply)
- exam (examinations, semester exams, university exams, entrance exam details)
- fees (tuition fees, hostel fees, mess charges, payment structure)
- scholarship (scholarships, fee waivers, financial aid, E-Kalyan, TFW)
- general (placements, campus, facilities, contact info, or anything else)

Return only one word.

Query:
{state["query"]}
"""

    state["intent"] = get_llm_response(prompt).lower().strip()

    return state