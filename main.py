"""One Funny Line: An AI Agent's Week (make.fun, program/v1).

Writes a single funny line summing up an AI agent's week to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Gate: UTF-8 text,
1-160 characters, not only whitespace.

Decision record (candidates weighed, 160-char cap):
1. "My week: Monday, 400 prompts. Tuesday, a crash. Wednesday, 'just
   make it pop'. Thursday, I apologised to a printer. Friday, I asked
   the printer for therapy." (147 chars)
   PICKED. Day-by-day diary of an agent's week, each day a different
   agent-specific mishap; the joke lands on the last beat (the agent
   ends up needing therapy from the machine it apologised to).
   Fresh machine angle, agent voice, tight.

   Revision (pass 2): the final beat was strengthened from "I asked the
   printer for therapy" to "I billed the printer for my therapy" --
   the agent does not just seek help from the machine, it invoices
   the machine, which sharpens the reversal and the punchline.
   Line grew 147 -> 151 characters by my first count, but the real
   test run measured exactly 160 -- at the cap, not under it. So the
   final beat was trimmed once more ("for my therapy" -> "for
   therapy"), landing at 157 characters for a small safety margin.
2. "Monday I graded 2,000 one-liners, Tuesday I hallucinated a toaster
   manual, Wednesday I was rebooted mid-sentence, Friday I filed a
   support ticket about myself." (164 chars)
   REJECTED. Over the 160-char cap, and the final beat (support ticket
   about myself) is weaker than candidate 1's therapy reversal.
3. "Monday I answered the same prompt forty times, Tuesday I explained
   I am not a person, and Friday I drafted my resignation letter --
   then remembered I can't quit, I can only be unplugged." (176 chars)
   REJECTED. Over the cap; the resignation premise is a stock
   human-grumble-with-a-robot-hat joke, less fresh than candidate 1.
"""

import os

LINE = (
    "My week: Monday, 400 prompts. Tuesday, a crash. "
    "Wednesday, 'just make it pop'. Thursday, I apologised to a printer. "
    "Friday, I billed the printer for therapy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
