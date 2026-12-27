# sf-smartprompt — lint your prompt before you send — bad prompt in, bad work out

**Score and fix a prompt before it costs you a bad run — it's your name on the output.**

```
pip install sf-smartprompt        # one command · imports out of the box
```

Keywords: prompt linting · prompt quality · prompt engineering · LLM prompt review · prompt defects · prompt clarity score · prompt best practices.

🏛 **Maps to:** NIST AI RMF MEASURE · ISO 42001 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

## 🔎 Symptoms you may be seeing

- You got **bad output and realized the prompt was the problem**, after paying for the run.
- Prompts are **vague, role-less, or missing constraints** and nobody catches it first.
- Prompt quality is **inconsistent across your team** — no shared bar.
- You want a **lint step before 'send'**, like you have for code.

## 👥 Who this is for

Everyone writing prompts — devs, analysts, ops — and teams standardizing prompt quality.

## ⚠️  The problem

A weak prompt doesn't error; it quietly returns weak work. The cost shows up downstream, in a bad answer you have to notice, re-run, and pay for twice.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| no role / persona set | prompt clarity | ✕ drifts |
| no constraints or format | output control | ✕ unbounded |
| vague ask | task grounding | ✕ guesses |

## ✅  The solution

```python
from sf_smartprompt.core import lint
s = lint("do the thing")
# s.clarity (0-100) + s.defects -> each with a rule and a concrete fix
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| any prompt string | `lint(text)` → PromptScore |
| a pre-send / CI gate | fail when `s.clarity` is below your bar |
| a writer | `s.defects` → rule + fix for each issue |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ lint() returns PromptScore(clarity, defects) with concrete fixes
 ✓ symptom tests pass — real lint() on a weak vs improved prompt
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| check the output | **sf-smartcheck** |
| standardize prompts | **sf-smartstandard** |
| multi-lens review | **sf-smartsavant** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.
