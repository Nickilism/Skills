---
name: quicker-action-authoring
description: Turn a task spec, an iOS shortcut, or another automation into an importable Quicker combination action (V1 JSON, double-encoded Data, module keys verified against a real sample), with import and sharing instructions. Also patches a delivered action.
---

# Quicker Action Authoring

## Language

Reply in the user's language. Write the skill file itself in English.

## Goal

Turn a task spec into an importable Quicker combination action saved as a V1 JSON file, with verified module encodings, and deliver it with import and sharing instructions.

This skill covers authoring only. It does not run Quicker, import the file, or mint a share link.

## Quick Path

Read this first. Every item is detailed later.

1. Normalize the request into a task spec with trigger, input, branching, network calls, and output.
2. Ground the file envelope from the real exported V1 sample before writing anything.
3. Confirm every module key and parameter name against the grounding sources. Never invent one.
4. Generate the file with a Python script that double encodes the inner Data string.
5. Validate the file against the checklist below.
6. Deliver the file with import instructions, the credential placeholder rule, and the honest limits.

## Hard Constraints

- Never invent a StepRunnerKey or a parameter name. Verify each one against the real sample, the quicker-rpc authoring docs, or the current V2 module reference.
- Never embed a real token, password, or API key in an action file. Use a clearly marked placeholder and tell the user to fill it in after import.
- Never promise a getquicker.net share link from this machine. Only the Quicker client can mint one.
- Never ask for the user's Quicker account password. It cannot help, because publishing needs the Windows client.
- Always author V1 JSON. Never hand author a .v2.json file without a verified V2 sample to copy.
- Always keep the same action Id when patching an already delivered action, so re-import updates it instead of duplicating it.
- Always say plainly that the import itself is unverified here, because this machine has no Quicker to test it in.
- Always validate before delivering. A file that only looks right is not done.

## Scope

Applies to:

- Generating a new Quicker combination action from a task spec or from another automation such as an iOS shortcut
- Patching an action file that was already delivered
- Answering how a Quicker action is structured and imported

Does not apply to:

- Running or testing the action inside Quicker
- Publishing, sharing, or installing the action
- Writing a V2 native .v2.json file
- Driving Quicker on the user's Windows PC

## Grounding Sources

Use these three sources in this order. Re-fetch them when the format is in doubt instead of relying on memory.

- The real exported V1 sample is the ground truth for the file envelope. Fetch `PotPlayer_20250213_201833.json` from the operations4304/PotPlayer-Obsidian repository on GitHub, branch main, with curl from raw.githubusercontent.com. Read its outer keys, its inner Data keys, and the exact shape of every step object before writing a new file.
- The QuickerHub/quicker-rpc repository holds per-module authoring docs at `docs/authoring-references/step-modules/authored/<module>.md` and multi-step patterns at `docs/authoring-references/action-patterns/*.md`. Clone it shallow and read the pages for the modules the action needs. The `http-json-api.md` pattern is the reference for any HTTP plus JSON task.
- The current V2 module reference at docs.getquicker.net under `v2/xaction/modules/<slug>/` shows each module's parameter table with Key, type, mode, and default. Use it to confirm parameter names and defaults. Slugs seen so far are `http` and `jsonextract`.

The quicker-rpc docs use a shorthand that is not the file format. They write inputParams as plain values and mark variable binding as `"name.var": "VariableName"`. The real file writes every input param as `{"VarKey": null, "Value": "..."}` and binds a variable with `{"VarKey": "VariableName", "Value": null}`. Translate the shorthand into the real shape. Never copy a shorthand block into a file unchanged.

## The V1 File Format

The outer object carries the action identity and metadata. Its keys must match the sample's key set exactly.

- `Row` and `Col` are 0. `ActionType` is 24, which means combination action.
- `Title` and `Description` are plain text. `Icon` is a URL string or null. `Path`, `Data2`, `Data3`, and `Children` are null. `DelayMs` is 0.
- `Data` is a string that contains the inner JSON. Build the inner object, serialize it with `json.dumps`, and store that string as `Data`. The outer file is then serialized a second time. Forgetting the double encoding is the most common structural mistake.
- `Id` is a fresh UUID for a new action. Keep the existing Id when patching a delivered action.
- `TemplateId` is null. `TemplateRevision` is 0. `UseTemplate` is false.
- `LastEditTimeUtc` and `CreateTimeUtc` are ISO timestamps. `SharedActionId` is an empty string. `ShareTimeUtc` is null.
- `AsSubProgram`, `SkipWhenStopRunningActions`, `SkipCheckUpdate`, `AutoUpdate`, `KeepInfoWhenUpdate`, `AllowScrollTrigger`, `EnableEvaluateVariable`, `IsTextProcessor`, `IsImageProcessor`, and `DoNotClosePanel` are false. `MinQuickerVersion` and `ContextMenuData` are empty strings. `UserLimitation` is null.
- `Association` is the default association object. Copy it verbatim from the sample instead of reconstructing it. It carries MatchProcess null, the processor flags false, ReturnImageFromFirstScreenShotStep true, ReturnTextFromGetSelectedTextStep true, empty text and file filters, and BrowserContextMenu null.

The inner object has five keys.

- `LimitSingleInstance` is true. `SummaryExpression` is `$$`. `SubPrograms` is an empty array. `Variables` is the variable list. `Steps` is the step list.

Every step object has the same nine keys.

- `StepRunnerKey` is the module key, such as `sys:http`.
- `InputParams` maps each parameter name to `{"VarKey": null, "Value": "..."}`.
- `OutputParams` maps each output name to a variable name string or null.
- `IfSteps` and `ElseSteps` hold nested step arrays for branching steps, or null.
- `Note` is a short Chinese or English remark that documents the step. `Disabled` and `Collapsed` are false. `DelayMs` is 0.

Every variable object has the same twelve keys.

- `Key` is the variable name. `Type` is 0 for text. Type 3 is image. Booleans and numbers live in Type 0 variables as strings, such as `"True"` and `"False"`, which matches how the sample stores success flags.
- `Desc` is an empty string. `DefaultValue` is an empty string. `SaveState`, `IsInput`, and `IsOutput` are false. `ParamName` is an empty string. `InputParamInfo`, `OutputParamInfo`, `TableDef`, and `CustomType` are null. `Group` is an empty string.

## Expressions and Interpolation

Quicker text parameters support two prefixes.

- `$$` starts interpolation. Write `{VariableName}` inside the text and Quicker replaces it with the variable value. Example: `"$$https://example.com/{itemId}"`.
- `$=` starts a C# style expression. Write `{VariableName}` to read a variable and use ordinary C# syntax around it. Example: `"$= {inputUrl}.Contains(\"x.com\")"`.
- A literal value has no prefix. Example: `"POST"`.

Use `$=` with an anonymous object for a JSON request body. Quicker serializes it automatically, which avoids brace escaping problems in hand written JSON. Example: `"$= new { url = {targetUrl}, engine = \"cecil\" }"`.

Use `$=` with `System.Text.RegularExpressions.Regex.Replace` for text cleanup, and always pair it with a fallback. Set that assign step's `stopIfFail` to `"0"` so a failed expression does not abort the action, then add a simpleIf step that copies the original text into the cleaned variable when the cleaned variable is still empty.

## Verified Module Catalog

Every entry below was verified against the real sample, the quicker-rpc authoring docs, or the current V2 module reference. Do not add a module that is not in this list without verifying it the same way.

- `sys:getClipboardText` reads clipboard text. Inputs are `format` with value `"UnicodeText"`, `waitMs` with value `"400"`, and `stopIfFail` with value `"1"`. Outputs are `isSuccess`, `output` bound to the text variable, `url`, `elapsedMs`, and `errMessage`.
- `sys:writeClipboard` writes to the clipboard. Inputs are `type`, `input` or `text` depending on the type, `successMsg`, and `stopIfFail`. Type `"auto"` with `input` follows the sample exactly and accepts `$$` interpolation. Type `"text"` takes a `text` parameter instead of `input`. Type `"clear"` clears the clipboard and takes no text.
- `sys:assign` writes one value into a variable. Inputs are `input` and `stopIfFail`. Outputs are `isSuccess`, `output` bound to the target variable, and `errMessage`. Use a `$=` expression or `$$` interpolation in `input`.
- `sys:if` branches on a condition. Its only input is `condition` holding a `$=` expression. Outputs are an empty object. True steps go in `IfSteps` and false steps go in `ElseSteps`.
- `sys:simpleIf` is the same as `sys:if` but normally carries only `IfSteps`, with `ElseSteps` null. Use it for guards such as showing a warning and stopping.
- `sys:regexExtract` extracts text with a regular expression. Inputs are `getGroup` with value `"0"` for the whole match, `data` holding `$$` interpolation of the source variable, `pattern`, `ignoreCase`, `singleLine`, `multiLine`, `rightToLeft`, and `stopIfFail`. Outputs are `matches` bound to the result variable, `match1 ` through `match5 `, `matchesCollection`, `isSuccess`, and `errMessage`. The output key `match1 ` carries a trailing space in the real file. Copy that spelling exactly.
- `sys:http` sends an HTTP request. Inputs are `url`, `method`, `header`, `cookie`, `bodyType`, `body`, `contentType`, `resultType`, `ua`, `expireSeconds`, `noAutoRedirect`, `forceProxy`, `skipCertVerify`, `showProgress`, `useSSE`, `sseSpName`, and `stopIfFail`. Outputs are `isSuccess`, `statusCode`, `respHeaders`, `respCookies`, `content`, and `imgResult`. The header holds one `Name:Value` pair per line. Never write Content-Type in the header. Use the `contentType` field or the body type instead. Body type `"JSON"` is the default for a JSON body. Result type `"Text"` fits a JSON API response. The timeout default is 100 seconds.
- `sys:jsonExtract` pulls values out of JSON text by path. Inputs are `data` holding `$$` interpolation of the JSON variable, `p0` through `p4` holding the paths, `dateAsString`, and `stopIfFail`. Outputs are `isSuccess`, `v0` through `v4`, and `rootToken`. Paths use dot hierarchy such as `data.output` or JSONPath such as `$..Products[*].Name`. A `list:` prefix forces array extraction. Set `stopIfFail` to `"0"` when the path may be absent, and branch on the empty result instead of letting the action abort.
- `sys:showText` shows text in its own window. Inputs are `type`, `text`, and `title`. Type `"NO_WAIT"` shows the window and continues at once. Type `"WAIT"` waits for the user to close it and can return edited text. Outputs are `isSuccess`, `windowHandle`, `resultText`, and `selectedOperation`.
- `sys:showWaitWin` shows or closes a wait window. Inputs are `mode`, `title`, `prompt`, and `progress`. Mode `"show"` displays the window. Mode `"close"` dismisses it. Other modes are `update`, `check`, `waitClose`, and `showAndWaitClose`. Progress uses the shape `"current/total"`. The window is a global singleton, so never open two at once. Show it before a long call and close it before presenting the result.
- `sys:openUrl` opens a URL. Inputs are `url` and `browser`. Browser `"default"` uses the system default browser. Other values are `chrome`, `chromeIncognito`, `msedgeApp`, `local`, `custom`, and `current`. Outputs are `isSuccess`.
- `sys:notify` shows a toast. Inputs are `type`, `msg`, `maxLines`, `style`, and `clickAction`. Type values include `"Info"`, `"Warning"`, and `"Success"`. Style values seen in the sample are `"Default"` and `"Style2"`.
- `sys:stop` ends the action. Inputs are `method` with value `"forcestop"`, `isError` with value `"0"`, `return`, and `showMessage`.
- `sys:comment` holds a remark. Its only input is `note`.
- `sys:stringProcess` transforms a string. Inputs are `data`, `method`, `srcEncoding`, and `stopIfFail`. Method `"urlEncode"` is verified in the sample. Outputs are `output`, `isSuccess`, and `errMessage`.
- `sys:strReplace` replaces text. Inputs are `type`, `input`, `batchReplaceData`, `escapeOld`, `replaceEscapes`, `useRegex`, `ignoreCase`, `singleLine`, and `multiLine`. Type `"batch"` takes `batchReplaceData` as lines shaped `old|new` separated by carriage return and line feed. Outputs are `output`.
- `sys:getWindowTitle` reads a window title. Inputs are `which` with value `"foreground"`, `winRectIncludeInvisibleBorder`, and `stopIfFail`. Outputs include `output`, `className`, `handle`, `pid`, `procName`, `path`, and `errMessage`.
- `sys:group` groups steps. Inputs are `skipErr`, `skipWhenDebugging`, `useMultiThread`, and `waitAny`. Its child steps live in `IfSteps`.

Other step keys appear in the real sample and may be used after reading their exact shape there. They are `sys:delay`, `sys:keyInput`, `sys:sendKeys`, `sys:waitClipboardChange`, `sys:getClipboardImage`, `sys:getCurrentTime`, `sys:everythingsearch`, `sys:WriteImageFile`, `sys:waitKeyboard`, and `sys:mouse`. Read the sample for their parameters instead of guessing them.

Boolean style in V1 files is inconsistent by design. `stopIfFail` is stored as `"1"` or `"0"` everywhere in the sample. Flag parameters such as `ignoreCase` are stored as `"false"` or `"true"`. Follow the sample's spelling per parameter instead of normalizing them.

## Workflow

- Normalize the request first. Write down the trigger, the input source, each branch condition, each network call with its URL, method, headers, and body, and the final output steps. Do not generate while any of these is still unclear.
- Ground the format next. Fetch the real sample and read the quicker-rpc pages for the modules the design needs. Confirm every key before use.
- Design the step list on paper. Prefer the patterns below over inventing new shapes. Use nested `sys:if` steps for branching, `sys:regexExtract` for pulling an id out of a URL, `sys:http` plus `sys:jsonExtract` for any REST call, and `sys:showWaitWin` around any call that takes seconds.
- Generate the file with a Python script. Build the inner object, serialize it with `json.dumps` using `ensure_ascii=False`, store the result as outer `Data`, and serialize the outer object the same way. Let the script handle all escaping. Never hand edit the double encoded string.
- Validate with the checklist below. Fix every failure in the generator script and regenerate instead of patching the file by hand.
- Deliver the file and the import instructions. Say plainly that the import is unverified here and ask for the exact import error if it fails.

Useful patterns:

- Clipboard input. Read the clipboard with `sys:getClipboardText`, then guard with `sys:simpleIf` on `$= !{inputUrl}.StartsWith("http")` holding a warning `sys:notify` and a `sys:stop`.
- URL routing. Nest `sys:if` steps on `{inputUrl}.Contains("...")` and assign the target URL in each branch with a `$=` expression.
- HTTP plus JSON. Call `sys:http` with `resultType` `"Text"` and bind `content` to a response variable. Then call `sys:jsonExtract` with `stopIfFail` `"0"` and branch on whether the extracted value is empty. In the empty branch extract the error field the same way. Finish with a guard step that assigns a plain language failure message when the result is still empty.
- Long call feedback. Insert `sys:showWaitWin` with mode `"show"` immediately before the long step and `sys:showWaitWin` with mode `"close"` immediately before the step that presents the result.

## Validation Checklist

Run every check before delivering. The file is not ready while any check fails.

- The outer JSON parses and the inner `Data` string parses as JSON.
- The outer key set equals the sample's outer key set exactly.
- Every step object carries the same nine keys as the sample's steps.
- Every StepRunnerKey is in the verified catalog above or was freshly verified against a grounding source in this session.
- Every `{VariableName}` reference inside a `$$` or `$=` string names a declared variable.
- Every OutputParams string value names a declared variable.
- No real token, password, or API key appears anywhere in the file. A placeholder such as `YOUR_KAGI_API_TOKEN_HERE` is present wherever a credential belongs.
- The action Id is fresh for a new action and unchanged for a patch of a delivered action.
- The file name ends in `.v1.json` and the file is saved where the user can download it, in the agent's output folder.

## Delivery

- Name the file `<ActionName>.v1.json`. A V1 file imports into Quicker 1.x directly and into Quicker 2.x through conversion.
- Tell the user the two import routes. On Quicker 2.3.1 and later, use the staging area plus button and choose import from file, or right click a scene tab and choose import into this scene. On Quicker 1.x, import the JSON file directly.
- Tell the user that the share link comes only from the Quicker client. After import, right click the action, choose share, and uncheck publish to the action library for a private share that only link holders can install. The website can only edit the information of an already shared action. It cannot publish one.
- Warn that re-importing a file resets any credential the user already filled in, because the file carries the placeholder. After re-import the user must fill the credential in again. Offer the manual alternative of adding or editing the changed steps in the designer instead, naming each step position and parameter.
- Warn that a shared action containing a real token exposes that token to everyone holding the link. The official sharing docs carry the same warning. Tell the user to restore the placeholder before sharing, or to keep the filled in action private.
- Report the import as unverified on this machine. When the user reports an import failure, ask for the exact error text and fix the generator, then regenerate and revalidate.

## Worked Example

The Kagi Summary action is the exemplar for this skill. It converts a 27 step iOS shortcut into a Quicker action.

- Input is clipboard text. A guard stops with a warning when the clipboard holds no link.
- Hacker News links match `news.ycombinator.com/item?` and route through the Algolia API after a `\d{8}` regex extraction. X links match `x.com` and route through r.jina.ai. Other links pass through unchanged.
- The HTTP step posts to `https://kagi.com/api/v0/summarize` with header `Authorization: Bot YOUR_KAGI_API_TOKEN_HERE` and a `$=` anonymous object body holding url, engine `cecil`, summary type `takeaway`, summary length `long`, and target language `ZH`.
- JSON extraction reads `data.output` with failure tolerated, falls back to `error[0].msg`, normalizes blank lines with a guarded Regex.Replace, and ends with a plain language failure message when both are empty.
- A wait window shows `正在总结，请稍候…` before the HTTP call and closes before the result window. The result is shown with `sys:showText`, copied with `sys:writeClipboard`, and the original link opens with `sys:openUrl`.
- The original shortcut embedded its author's captured Kagi API token. The skill never reproduces that value and never ships it in the action file. The user fills in their own token from their Kagi settings page.
- The user imported the file on 2026-11-26 and confirmed it runs end to end. The wait window was added the same day after that confirmation. The import itself was never verified on this machine.
