# Brief for the seam agents (2026-12-03)

You are developing one open question ("seam") at the level of the mathematical core of a note on identification
through reduced models. The question matters for its own sake, independent of any application.

## Read first
- `/Users/pmahon/Research/Statistics/identification-through-reduction/notes/CORE_SUBSTRUCTURE_2026-12-02.md`, the whole
  file. It is the core: the setting, three levels (sets, functions, first order), and Q2 and seam 1 worked, with their
  prior art. Use its notation.
- For context only, skim `/Users/pmahon/Research/Statistics/identification-through-reduction/paper/core.tex` §2.3, §3.2
  (eq:tube), §4 and §5.
- For the user's broader question, read `/Users/pmahon/Research/Mathematics/Resolvent_Framework/WHY.md`: when do local
  views, each correct as far as it goes, add up to one world, and what do they say when they don't?

## What to produce
One file, `/Users/pmahon/Research/Statistics/identification-through-reduction/notes/seams/SEAM_<letter>_2026-12-03.md`,
beginning `reviewed: false`, containing:
1. **One concrete case first**, worked plainly, before any general statement.
2. **Statements**, each with a proof or a proof sketch. Mark your own mathematics ⟦HAND⟧ (or ⟦HAND, unverified⟧ if you
   are not sure). Say what each statement is for.
3. **Checks.**
   - Before running any computation, write its *defeat condition* into the file: the outcome that would show the
     statement false.
   - Then run it and record the outcome, with numbers.
   - Use the smallest examples that could fail. After a check, say whether a short hand argument explains the result.
     If one does, the check is not evidence for anything more general.
4. **Prior art you suspect**, with names. Do not claim anything new. A separate scout is searching. Say "likely owned
   by …" or "not known to me".
5. **The sharpened open question**: what is still open after your work, stated as precisely as you can, and the
   smallest unexplained case.
6. **Bearing on the question** in WHY.md, in two or three sentences, with honest distance. Do not overclaim.

## Rules
- Plain style: short sentences, few commas, active voice, no metadiscourse. Define a term once. Lead with a picture or
  case.
- **Compute small.** The machine is a laptop shared with other agents running now. Keep every Python run under about
  200 MB and 2 minutes. Wrap each run as `perl -e 'alarm shift; exec @ARGV' 120 python3 script.py`. Put scripts in
  `/Users/pmahon/.claude/jobs/898b1db8/tmp/seams/<letter>/`. No Lean in this pass.
- **Edit nothing** except your own SEAM file and your scratch folder. Do not touch the paper, the log or the core note.
- No new symbols unless needed. Reuse the core note's notation.
- Your final reply: the file path, the main statements in one line each with their status (proved by hand / checked
  numerically / conjectured / refuted), and the sharpened open question.
