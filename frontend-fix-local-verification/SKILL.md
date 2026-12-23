# Verify frontend work locally before pushing

## Find the problem before fixing it

- Restate the intended behavior as a short state sequence before touching code when the request involves animation, toggling, or timing. Mark any step you are guessing and settle it with the user when the guess would change the implementation.

- Reproduce the reported defect locally first and measure it. Read computed styles, element counts, state transitions, or pixel values from the running page instead of naming a cause from reading the code alone.

- Profile before patching performance. Measure the single step cost first, such as per item layout reads interleaved with writes forcing repeated reflow across hundreds of items. Debounce and delay hide that cost without removing it. Batch reads before writes, skip animation off screen, and reuse nodes only with the animation lifecycle check below.

- Separate the layers with evidence. Check stale cache, whether the deployed build matches the commit, and whether the defect exists in a local build of that commit. When the user says a fix changed nothing, verify the deployed signature before proposing the next cause.

- Treat a user report from a real device as evidence to reproduce, not as a perception to explain away. When two views disagree, such as a tuner and the live page or a phone and a desktop, find the differing parameter or rendering path before adjusting values.

- Stop at diagnosis when the user asks you to judge the cause first. Report the reproduced evidence and the cause it supports, then wait.

- Write the interaction state table before coding when selection, hover, animation, and navigation interact. Cover pointer down, pointer up, tap, mouse enter, mouse leave, switching to another item, and returning from the destination page.

- Drive every visible sign of selection from one state value. The outline, the animation, and any label read the same selected item, so switching selection stops the previous item in the same update that starts the next one.

- Preserve the existing primary gesture unless the user explicitly changes it. If one tap already navigates, do not quietly turn the first tap into select only and the second tap into navigation. Name that conflict and settle the selection timing before coding.

- Treat touch hover as its own case. A tap can leave a sticky hover style on iOS while the selected item has moved on, so gate hover by pointer type and never let it double as selection state.

- Restate the effect mechanism before adding an interaction to an existing animation. A flip, a fade, and a colour tint are different effects, and the new interaction must reuse the mechanism and mode detection the existing animation uses instead of replacing it with a simpler paint. Verify the mode flag lives on the element you test.

## Hold the named scope exactly

- Write the scope before editing. Name the variant, page kind, and width asked for, and list neighbouring surfaces that must stay unchanged, such as the other theme variant or desktop beside mobile. Right on the named surface and also landing on a neighbour is a defect.

- Gate shared code by that scope, behind the variant class or inside the matching media query. Then verify the neighbour in the browser and confirm its layout and computed styles are unchanged.

- Delete exactly what was named. Removing a phrase from a readout does not remove the readout. Afterwards drive the state that shows it and confirm the rest of the summary, count, and controls still appear.

- Restate placement quantifiers when two readings give different counts. Every page, every spread, and only the last page differ. State which you are building and how many instances result on the largest page.

- Copy a reference style as a full computed set. Matching words and font while letter spacing, size, or position differ is not matching. Measure reference and copy and require the numbers to agree.

- Apply a performance fix to every sibling control on the same path. Deferred rendering that fixes dragging must also cover preset buttons, tested on the largest dataset.

- State whether a new option replaces or coexists with the form it revises, and count the resulting instances on the page. Implementing an added panel while the original form stays leaves two competing forms the user never chose. Removing colour or fill also needs a scanability check in the real list, because a cleaner tag can become harder to recognise.

- Split drag feedback from heavy work. Colour, position, and readout follow the pointer in the same frame, while list rebuilding may lag behind a short debounce. Verify both halves.

- Capture a mid animation frame of a page turn. Content must move with the turning leaf, not swap in after the turn completes.

- Test returning to a page through the real link and the back button. Animations resume and no greyed or frozen state survives the return.

- Report touch target size in pixels and enlarge it past the visible mark when fingers miss. When the user names an edge, align by that edge so nothing hangs outside the track at rest.

## Research open design direction before inventing variants

- Research named, established references first when the direction itself is open, such as a chart form, a colour system, or a toggle style, and no reference is settled yet. Adapt what the references do to the page and its existing palette, card, and type system instead of inventing variants from generic rules.

- Preview a visual change in the whole page, on the real background, beside its neighbouring cards, at its real size and in the position it will occupy. An isolated component preview is only for judging logic, because warmth, contrast, and fit cannot be judged off the page.

- Inventory everything a component contains and displays across all its states before renaming or relabelling it. A name must cover every selected condition and readout the component can show, not only its most obvious one, and sibling cards must agree on title font, padding, count format, spacing, and colour.

- Derive the shared standard from sibling cards before coding a new one. State padding, title distances, size, readout format, and baseline rule, then reuse the exact sibling header markup. A header tuned with offsets is a second design language.

## Preserve signature details from a handoff

- Extract a checklist from a handoff document before coding, naming its signature animation or interaction and each acceptance item. Adaptation decisions such as keeping multi select, live data, or dark mode must not quietly drop the signature detail.

- When writing a handoff, include complete code, not search fragments. Paste whole rules and functions with file and line references, check braces close, and list known gaps and undecided semantics.

- Update the shared handoff index in the same turn a handoff is received, accepted, or superseded. Mark finished tasks archived, leave only current tasks on the index, and read it back instead of waiting for the user to notice stale entries.

- Animate only the change. When items are added to a selection, only the newly selected item plays its entrance animation and already selected items stay settled. Test select, select another, deselect, and clear in sequence.

- Cap readout text at the maximum selection and test the longest real label at the narrowest width. A four character name in a three column index truncates when letter spacing, leader dots, and count width exceed the column and flex shrinks the name. Protect the name from shrinking, then measure at phone and smallest widths. Use a counted form when listing every item would overflow.

## Verify shared components element by element

- Build a parity matrix for a shared component. Rows are every page, columns each visible element and property. Compare computed styles and bounding boxes in the browser, because code presence does not prove it renders the same.

- Check inherited container styles on each page before blaming a font or a cache. A readout or footer placed inside a differently styled container inherits its font, uppercase transform, and letter spacing, so set the properties the component needs on the component itself and confirm them in computed style on every page.

- Prove fonts actually loaded in any comparison render. Wait for the named faces with the Font Loading API and screenshot it yourself. A render in fallback type invalidates the comparison, and an external font service may fail on the user's network, so prefer an embedded subset for a short string.

- Reuse the existing drawer, card, or toggle when a new page needs the same job. Rebuilding it creates a second behaviour to maintain and a visible inconsistency. When reuse is impossible, name the difference and settle it before coding.

- Click every new entry point at its real coordinates in the local browser, on every instance it should serve and not only the current year or item. Confirm nothing overlays it, its position did not move when you fixed its stacking, and the destination carries the right scope.

- Check layout containment after any sizing or centring change. Confirm no horizontal overflow at phone and desktop widths, card titles still align with sibling cards, and centring applies only to the region meant to centre, not to the title row above it.

- Prove every intended style rule matches something on every page. Count selector matches and check id versus class naming, because a rule matching nothing changes nothing while the report claims it applied. Follow with the computed value.

- Compare measured geometry, not screenshots, before saying one page matches another. Record bounding box, centre, title baseline, and gaps above and below on every page, and require the numbers to agree. Predict which way a margin change moves the element and verify the measured move.

- Fix alignment through the shared component, not per card offsets. Repeated nudges mean the header structures differ. Replace the odd header with the sibling component and move the whole row when it sits too low, keeping title and readout alignment.

## Test filter, sort, and count invariants

- Check that adding a filter never increases the result count. A derived set such as a top rated list is computed over its stated scope and then intersected with other filters, unless the user explicitly wants it recomputed inside each filter. Test each filter alone, then combined, and compare counts.

- Run a messy sequence and return to default. Select several tags across groups, deselect them in a different order, clear all from the title or clear control, and confirm the default sort, animation, and counts resume with no frozen or greyed wall. Sort order changes only when the user uses the sort control, never as a side effect of filtering.

- Inspect the tag itself after selection and deselection. No leftover focus or active ring, no flash frame on tap, and the same check on every tag group, because groups often carry separate styles.

- Test touch gestures on the component and on the page around it. A swipe meant for the component must not scroll the page, a tap must still activate, and scrolling must still start from outside the component. Set the touch action on the component before the gesture begins, not in a handler that runs too late.

- Test taps with the real touch event sequence, not a synthetic click. On iOS a tap can fire compatibility mouse events after touchend, and a library can answer those by cloning a page or showing a corner shadow over the control, so the click lands elsewhere or is swallowed while a desktop browser still delivers it to the control. Simulate that full sequence and record the click target. For a tap control inside such a library, act on touchend and prevent the compatibility mouse events, keep click for mouse and keyboard, and guard against double activation.

- Clamp animated count progress to the range from zero to one and start from the first frame timestamp the animation actually receives. Check the first frames on load and on change for negative or overshooting values, and check digit spacing against the neighbouring text.

- Model presets and a range slider as different shapes. Presets can form a disjoint union, low plus high with the middle excluded, while a slider is one interval. Compute list, highlight, and hit count from one predicate, never the count from slider endpoints while the list uses the union.

- Test disjoint presets explicitly. Select lowest plus highest and confirm the middle stays excluded in list, highlight, and count. Dragging clears presets, clicking a preset moves slider and highlight, and clear all resets slider, presets, count, and list together.

- Run filter sequences at fast and slow timing, in and out of the viewport. Wait for leave and entrance animations to finish between select and deselect steps, in both orders, and count blank or fully transparent items at the end. A finished leave animation with forwards fill can survive node removal and reuse, and a detached node may no longer report it, so save the animation handle, cancel it before detaching and again on reuse, and clear or trigger any off screen item left transparent pending entrance.

- Settle what a hit count counts before coding. Decide whether it covers only this card or the intersection of every active filter including search, then test selecting only another card filter.

## Run the full cycle locally

- Build or serve the project on this machine and drive it in a local browser at phone and desktop widths before any push. A push or deploy is never the test.

- Exercise the whole behavior, not only the changed moment. For a looping animation, watch at least two full cycles and check the start state, every transition, and the return to the start state.

- Write down the invariants and check them by counting, such as each cell changing once per round and a toggle returning to the original state on the second click without a refresh.

- Test the edge counts the real data can produce. Cover a pool larger than the visible cells, a pool only slightly larger, a pool smaller than the cells, and the smallest realistic count such as a new period with one item.

- Check the previously fixed defects again after each change. A fix for one symptom that revives an earlier one is a failed fix, and the local run is where that gets caught.

- Test cancelled and short gestures, not only completed ones. A swipe below threshold, an early release, and a hover leaving mid preview must restore every control. Controls on a moving leaf sit inside it, appear when the turn completes, and align by measurement to the named neighbouring edge or page number baseline.

- Run the animation trigger matrix after any adjacent change. Cover first entry direct click, filter change, clear to default, and the trigger that worked before. Verify initial items against the stated selection, order, and threshold computed from the data.

- Treat cold start and refresh as separate states from each other and from back return. A flash or frozen grey state in any one fails, and a user supplied reproduction sequence, such as cold launch clean but refresh flashing, becomes the exact test case to rerun before claiming a fix.

- Test first entry separately from later clicks when a transient element expands then collapses on load, such as a search row probe. It can shift the page during an anchor scroll and hide the target heading, while the second click lands correctly. Cancel its timer and collapse it without animation before measuring the scroll target, then compare first and second click heading positions.

## Test transition, placeholder, and empty states

- Enumerate the states around a change and run them in sequence. Cover loading placeholder, first paint, asset decode, swap to real content, filtering to no results, returning to results, and clearing every filter back to the default.

- Clean up empty state artefacts when content returns. A no results placeholder disappears once results exist again, and clearing a filter leaves no empty clear control behind.

- Treat code presence as different from correct rendering. When the user reports no change, verify the deployed signature first, then reproduce the exact viewport and state or ask for a screenshot before leading with a cache explanation.

## Check every surface the change touches

- List every page, template, and generated file inside the named scope that should carry the change before editing. Generated siblings such as annual or archive pages are the ones most often missed.

- After a batch edit, grep a distinctive signature of the new code in every file on that list and confirm each one actually changed. A script that reports success is not proof that every file matched.

- Verify each surface in the local browser, not only the homepage. Confirm the behavior, the default state on first load, and any toggle in both directions on each kind of page.

- After an approved push, verify the deployed site itself and name the commit or version marker you confirmed. Check every mirror the project publishes to, and say plainly when a cache-busting link is only there to bypass a stale cache.

- Keep pushed, deploying, and live as three different claims. Do not tell the user to look, and do not call a change live, until fetching the deployed page shows the new code signature or version marker. A successful push with deployment still catching up is reported as exactly that.

- Check the deployment trigger covers every changed file. Read the workflow path filters, because an unlisted changed file triggers nothing even beside a listed one. When a file is not covered, say a manual run or a listed file touch is needed, and confirm a deployment run was created.

- Measure the push payload and batch files into the fewest approvals under the size limit. Embedding a shared library into many generated files multiplies payload and approval cards, so extract it to one shared file. Never suggest an always allow setting unless documentation or the actual card shows it exists.

- Apply handoff changes one at a time when the fault only shows on a device. A bundle of changes cannot show which one helped or hurt, so test and keep each separately, and when the result is worse than before the handoff, revert to the pre handoff state instead of stacking another guessed fix on top.

## Report what was verified

- Report the root cause with the evidence that pinned it, the local checks you ran, and the surfaces you checked. Name anything only a real device can settle, such as Safari rendering feel, as the user's to confirm.

- Hold the change locally until the user says to push when that is the working agreement for the project. When a regression slips through anyway, revert to the named good commit, verify the revert locally, and say which version is live.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Give adjustable sliders when the user must judge a parameter that description cannot settle, such as colour, opacity, or timing, and take back the numbers they pick.

## Reference files

- [Detailed checks](references/detailed-checks.md) holds the checks for open design direction, handoffs and their token cost, neighbouring card forms, dynamic counts and readouts, prototypes and tuners, browser chrome colour, animation origin, placeholder continuity, settling, focus, tangled components, and timing defects that will not reproduce locally. Open it with `muse.read` when the task involves any of those.
