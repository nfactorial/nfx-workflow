<!-- Spec: auto-build. Behaviour changes go through it. -->
# Auto build: the finish session's report

Write the session's section (above the `---`), and rewrite *Your turn* (below it) at the
report's top, after its Base line, from every session's items (`L-auto-report`): copy this
skeleton and fill it in. It holds the parts' order, and the bullets after it what fills each; a
part with nothing in it is left out.

  ```
  *To read:*
  - <change>: folded (<commit>) | committed, not folded (<commit>, <M item>)
  - **Done for you**
    - **<ID>** <what was done>
  - **Left as is**
    - **<ID>** <the item>
  - Verification: <the end verification's verdict> · Reviews: <the end reviews' verdicts>
  - Run: <what slowed the run>
  ---
  ## Your turn

  **Waiting on your direction**
  - **<ID>** <its question>: <the condition or misreading>; waiting: <work>
  **Set aside and must-fix**
  - **<ID>** <side branch or patch | what is left>; waiting: <work>
  **Human checks**
  - **<ID>** <change>: <verdict>; not tried: <parts>; evidence: <folders>
  **Decided for you**
  - Session <n>: **<ID>** [near: <n>] <the answer>: <the reason>
  **Design gaps**
  - **<ID>** <what the decision fixed>: extend <the design doc>
  - `/nfx:interrogate <the design doc>`
  ```

- *To read:* **Done for you**, each item the tidy round closed and the fold's consistency
  edits; **Left as is**, the items recommended *leave* and not referred; the `Run:` line, from
  the build's section and this session: fix rounds and their triggers, any round limit hit,
  transient files ignored, anything else that slowed it. The change's *Older
  guesses*, when not empty, go under its line as a single run's report shows them, with no item
  ID; the answerer is never given them.
- **Waiting on your direction:** each open item the answerer didn't decide (parked, sent
  back, given no verdict or never seen, reopened, or a **D** item of the fold), with the work
  waiting on it.
- **Set aside and must-fix:** each **W** item and each open **M** item. **Human checks:** each **H** item.
- **Decided for you:** one line per item the answerer decided, grouped by session; in each,
  the `near` items first, each tagged with it, then the rest by ID. An item
  listed here is not also under *Done for you*.
- **Design gaps:** each decided item with `near: 2`, with what the decision fixed and the
  design doc the feature's index header links (the one-file spec's); with none, the line says
  so and names the design folder mirroring the feature's specs folder.

The chat gets a short summary: the change and outcome, its commits, the count in each part
of *Your turn*, and the report's path. There is no notification and no walk-through.
