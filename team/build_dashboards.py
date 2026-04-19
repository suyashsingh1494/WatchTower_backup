import re
import os
from interview_prep.question_bank import DSA_QUESTIONS, SQL_QUESTIONS, SYSTEM_DESIGN_QUESTIONS, SPARK_QUESTIONS

def generate_question_html(q):
    q_meta = f"{q.get('topic', 'General')} · {q.get('difficulty', 'Medium')}"
    if 'companies' in q:
        q_meta += f" · {', '.join(q['companies'][:2]).upper()}"
        
    expert_bullets = ""
    # Use key_points if available (System Design), otherwise use a placeholder
    if 'key_points' in q:
        for pt in q['key_points']:
            expert_bullets += f"<li style='margin-bottom: .75rem;'>{pt}</li>"
    else:
        # Default points for coding questions (example logic)
        expert_bullets += f"<li style='margin-bottom: .75rem;'>Analysis: Evaluate time/space constraints (O(n)).</li>"
        expert_bullets += f"<li style='margin-bottom: .75rem;'>Edge Cases: Handle empty inputs and null values.</li>"

    html = f"""
      <details class="q-detail">
        <summary class="q-summary">
          <div class="q-meta">{q_meta}</div>
          <div class="q-title">{q['title']}</div>
        </summary>
        <div class="q-answer">
          <p><strong>Prompt:</strong> {q['prompt']}</p>
          {"<p><strong>Hint:</strong> " + q['hint'] + "</p>" if 'hint' in q else ""}
          {"<p class='q-companies'><strong>Tagged at:</strong> " + ", ".join(q.get('companies', [])) + "</p>" if 'companies' in q else ""}
          <details style="margin-top: 1.5rem; background: rgba(0,0,0,0.2); border: 1px solid var(--border); padding: 1rem; border-left: 2px solid var(--amber);">
            <summary style="font-family: 'Open Sans', sans-serif; font-size: 0.95rem; font-weight: normal; color: var(--amber); cursor: pointer; outline: none; list-style: none; display: flex; align-items: center; gap: 0.5rem;">
              ▶ Show expert answer
            </summary>
            <div style="margin-top: 1rem;">
              <ul style="padding-left: 1.25rem; margin-bottom: 0;">
                {expert_bullets}
              </ul>
            </div>
          </details>
        </div>
      </details>"""
    return html

def build_hub():
    print("[*] Building Intelligence Hub...")
    with open("intelligence-hub/template.html", "r") as f:
        template = f.read()
    
    # Combine theory-focused categories
    theory_list = SYSTEM_DESIGN_QUESTIONS + SPARK_QUESTIONS
    theory_html = "".join([generate_question_html(q) for q in theory_list[:10]])
    
    # Combine coding-focused categories
    coding_list = DSA_QUESTIONS + SQL_QUESTIONS
    coding_html = "".join([generate_question_html(q) for q in coding_list[:5]])
    
    template = template.replace("{{THEORY_QUESTIONS}}", theory_html)
    template = template.replace("{{CODING_QUESTIONS}}", coding_html)
    
    with open("intelligence-hub/index.html", "w") as f:
        f.write(template)
    print("[+] Hub Built.")

def build_job_board():
    print("[*] Building Job Board...")
    with open("job-search/template.html", "r") as f:
        template = f.read()
    
    # For now, we just pass the template through (it's already using global.css)
    # Future: inject live job stats from jobs.db here.
    
    with open("job-search/index.html", "w") as f:
        f.write(template)
    print("[+] Job Board Built.")

if __name__ == "__main__":
    build_hub()
    build_job_board()
