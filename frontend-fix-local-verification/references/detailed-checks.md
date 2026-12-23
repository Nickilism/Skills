# Detailed frontend checks

Open this file with `muse.read` when a frontend task involves open design direction, a handoff or its token cost, dynamic counts or readouts, a prototype or tuner, browser chrome colour, settling or focus detail, or a timing defect that will not reproduce locally. The main skill holds the gates that apply to every fix. This file holds the checks that apply only in those cases.

## Diagnose and design

- Stop inventing after a first invented round is judged worse than the original. That verdict means the direction needs research or a different form, not another round of self invented colours or shapes.

- Show placement options in place when the layout position is undecided. A mockup of a control in a position the real page does not have costs a round and settles nothing.

## Handoffs, counts, and readouts

- Estimate where handoff cost actually sits before optimising it. Reading large repository files, screenshot rounds, tool loading, entry search, and QA with no stop loss usually dwarf a few hundred words of handoff text. Cut those big heads first and never cap handoff clarity to save a small share, because an unclear handoff costs a full extra round.

- Inventory neighbouring card forms before choosing a form for a new card. Do not repeat the adjacent form, such as a second histogram beside a distribution card. Put the effort into the new card's own job, such as selecting a range.

- Verify every checklist item in the local run before reporting the handoff implemented. When an adaptation would change the signature detail, say so and settle it before coding.

- Reserve space for dynamic counts and labels so a changing number does not reflow neighbouring cards. Check digit width, label wrapping, and card height at the smallest and largest values.

- Check readout text spacing against the sibling readout exactly, including spaces around the number and the number side margins. The same words at the same size can still sit differently when one readout carries an extra space the sibling does not.

## Make prototypes and tuners match the live page

- Simplify the test view when the user must judge logic rather than looks. A plain black and white or numbered version makes repeats and missed cells visible at a glance.

- Carry the values the user picks back into production unchanged, then compare the live result against the prototype at the same values before reporting success.

- Build a comparison or slider tuner from the live parameters, assets, and filter chain. Slider defaults start at the current live values, and each slider maps to exactly the property it will change in production.

- Apply each visual effect once and in the same place as production. A filter or overlay applied on a different layer in the prototype makes the tuned values wrong when they move to the live page.

- Confirm every image in a prototype actually loads before sending it. Embed the assets or use reachable URLs, then screenshot the prototype yourself and look at it.

- Design a subtle effect comparison so the difference is actually visible. Enlarge the same asset, run both versions side by side in sync, and add a freeze strip plus a slow motion option. Never ask the user to judge a subtle timing or brightness change from a whole wall where a few small cells change at random.

## Handle device only browser chrome colour

- Remember that browser toolbars cannot show page texture. Safari paints the top and bottom bars from a solid colour it samples or derives, so a textured page background will meet a solid bar and the seam is a colour matching problem, not a coverage problem.

- Measure the rendered average colour of the textured background, then align the solid colours the browser reads to that average while keeping the visible page unchanged with an opaque base layer under the texture.

- Check which element owns each screen edge before changing layers. A fixed or sticky element spanning the width can supply the colour Safari samples, and stacking the same translucent texture on both the html and body layers darkens only the overlap and creates the seam it was meant to remove.

- Stop after two failed attempts on a device only visual fault. Write a precise problem description for another agent or a fresh look, covering the phenomenon, the current code, what was tried, and what is still unknown, instead of pushing a third guessed fix.

## Animation origin and placeholder continuity

- Match the animation origin the design describes. An element that grows or emerges from inside another element must start hidden inside it and extend, not slide in from the air above it.

- Keep placeholder and base colours continuous with the destination. The placeholder matches the card it becomes, the base under the content carries the same colour treatment the user picked, and the swap crossfades or holds steady with no intermediate grey, white, or black flash.

- Never show a wrong or previous asset during inflow. Preload and decode the incoming asset while it stays hidden, and reveal it only when it is the asset that belongs in that slot.

## Settling, focus, and tangled components

- Align a settling animation end state with the initial layout grid, so a stopped item sits in the same slots it started in. Scale settle speed with the distance left to travel and cap the total settle time, then test a brief sweep across several items as well as a long hover, because a fixed slow speed crawls after a sweep.

- Check focus rendering on the real input. The focus ring must not be clipped by an overflow hidden container and must follow the border radius, which in Safari can mean a shadow ring instead of an outline. Keep input text at 16px or larger so iOS does not zoom on focus, while the placeholder may stay smaller.

- Prefer a clean rewrite of a small tangled component over another patch when layered patches keep producing new faults. Say so plainly and keep the data and interface contracts intact.

## When local evidence runs out

- Ask the user for a screen recording when a timing defect cannot be reproduced locally. Frame by frame evidence beats another round of guessed parameters.

- Split a long running project into a fresh side chat when the thread grows heavy enough that earlier decisions start getting lost. Carry the settled parameters and rejected options into the new thread in writing.
