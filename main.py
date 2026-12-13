"""One line to your boss you'd never send (<=200 characters).

Candidates drafted and critiqued:
1. "My boss is annoying and meetings are pointless."
   Critique: generic, no exact moment; loses on specificity instantly.
2. "At 2:07am you texted 'quick question?' about final_v7_REAL, then renamed it at 2:09."
   Critique: specific timestamps, but the punchline is only mild exasperation.
3. "We're a family here — the kind where Dad steals my allowance and calls it synergy."
   Critique: funny metaphor, yet 'family' is a well-worn corporate cliche.
4. "You asked for feedback, then scheduled a meeting about my tone."
   Critique: relatable and true, but it reads like a complaint, not a detonation.
5. "At the all-hands you presented my idea as yours, renamed it, then assigned me to build it by Monday."
   Critique: strong moment; needs a twist so the ending lands harder.
6. "Per my last email, sent at 11:58pm on Friday: per my last ounce of patience."
   Critique: neat echo, but the moment is thinner than idea theft or nepotism.
7. "Congrats on promoting your nephew over me; his first task was asking me how to do the job."
   Critique: very specific and honest; can sharpen by adding what he did with the training.
8. "Your 'quick question' at 6pm on Friday had a 14-slide deck attached."
   Critique: vivid detail, short; the twist is decent but not personal enough.

Revision: candidate 7 wins, but "asking me how to do the job" is only the
setup. The twist: he then passed my own training doc upward as his work —
nepotism and idea theft in one gesture, and the last clause is the sting.
Candidate 5's all-hands theft was the runner-up; the nephew version is more
personal, more honest to the no-consequences premise, and ends sharper.
"""

LINE = (
    "Congrats on promoting your nephew over me — his first act as my boss "
    "was asking me to train him, then forwarding my training doc to you "
    "as his onboarding plan."
)


def main() -> None:
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass


if __name__ == "__main__":
    main()
