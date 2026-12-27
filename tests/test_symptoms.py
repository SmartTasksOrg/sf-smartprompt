"""Does this match what you're seeing?  —  sf-smartprompt symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartprompt.core as sp

def check_symptom_vague_prompt_is_flagged():
    """SYMPTOM: a vague prompt returns weak work and you pay to re-run."""
    weak = sp.lint("do the thing")
    assert weak.defects and weak.clarity < 100
    return weak

def check_symptom_fixes_are_actionable():
    """SYMPTOM: you know it's bad but not how to fix it."""
    weak = sp.lint("summarize this")
    assert all(hasattr(d, "fix") and hasattr(d, "rule") for d in weak.defects)
    return weak.defects


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_vague_prompt_is_flagged():
    check_symptom_vague_prompt_is_flagged()
def test_symptom_fixes_are_actionable():
    check_symptom_fixes_are_actionable()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartprompt — do these symptoms match yours?")
    print("=" * 72)
    weak = check_symptom_vague_prompt_is_flagged()
    print("\n[1] 'Bad output, and the prompt was the problem.'")
    print(f"    lint('do the thing') -> clarity={weak.clarity}/100, {len(weak.defects)} defects  -> caught before you send")
    defects = check_symptom_fixes_are_actionable()
    print("\n[2] 'I know it's bad but not how to fix it.'")
    for d in defects[:3]:
        print(f"    - {d.rule}: {d.issue}  ->  fix: {d.fix[:60]}")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
