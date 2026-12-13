# Film engine: how a chapter is built from chapter 7 on

Rulebook v8, A2 and D1 (13 Dec 2026, Sam: "If something can improve our workflow then use it"). Chapter 6 and earlier
keep their own builders (`doc_ch5.py`, `doc_ch6.py`).

## What changes for the builder

| Before (ch4-ch6) | Now (ch7 on) |
|---|---|
| Cut times typed in code (`CUT = [0.0, 3.3, ...]`) | Shots start at their first line (minus `lead`, 0.3 s) or an `at` anchor in plan.json |
| A trimmed pause shifts every later time by hand (`TM()` in mix_ch5) | Rebuild the timeline; every later shot and sound cue moves with it |
| One JPEG per frame, ~9,000 per chapter | One cached clip per shot (`cache/clips/<key>.mp4`), joined without re-encoding |
| Fixed shots found by hand (`ONLY=30,52`) | A shot renders again only when its drawing, files, length or words changed |
| Restart = render lost, background jobs killed at turn end | Rerun the same command; at most the one half-written shot is redone |
| `plan-merge.py` copies job/changes/layers into META | META is written from the plan, with the rulebook and style-sheet versions read from the rule files |
| Sound effect times typed in the mix | `sfx` cues on the plan rows, anchored to a word, resolved to `cues.json` |

## plan.json rows (the approved beat sheet plus how to draw it)

```json
{"id": "S07", "type": "document", "lines": ["f7-07"], "job": "...", "changes": "...", "layers": ["..."],
 "label": "DALTON · 1798", "files": ["dalton1798_p31.jpg"], "real_share": 1.0,
 "recipe": "page_markup", "params": {"box": [300, 420, 1600, 520], "mark_word": "green"},
 "at": {"word": "green", "offset": -0.2},
 "transition_in": {"kind": "iris", "dur": 0.6, "at": [960, 560]},
 "sfx": [{"file": "SFX-017_ink_line.wav", "at": {"word": "green"}, "gain_db": -8}]}
```
Plan-level keys: `card` (s before the first word), `lead` (0.3), `tail` (3.0), `kit_version` (bump when a shared helper
changes how frames look), `encode` ({"crf": 16, "preset": "medium"}), `fps`, `size`.
Anchors (`at`): `{"t": 0}`, `{"line": "f7-03", "offset": -0.3}`, `{"line": "f7-03", "end": true}`,
`{"word": "dalton", "after": "f7-03", "nth": 1}`, `{"after_prev": 2.0}` (a detail insert 2 s into the previous shot).
Anything that changes pixels must sit in `recipe`, `params`, `files`, `label`, `transition_in` or `draw`; other fields
(job, changes, layers, ...) are META only and never trigger a render.

## The builder (doc_chN.py)

```python
import film_engine as FE
import doc_layers as LY                                   # shared kit

@FE.recipe("page_markup", deps=[LY])                      # deps: code that also counts towards the shot's key
def page_markup(shot):
    page = LY.page(shot.file(shot.row["files"][0]))       # heavy work once per shot
    t_ink = shot.word_t(shot.params["mark_word"])         # times are relative to the shot: never use film time
    def render(t, d):
        return LY.ink_under(page, shot.params["box"], FE.ease((t - t_ink) / 0.4))
    return render, {"move": {"kind": "push", "scale": [1.0, 1.05], "shift_px": [0, 0], "rot": 0},
                    "text": [{"kind": "underline", "anim": "words", "t_in": round(t_ink, 2), "t_out": round(t_ink + 0.4, 2),
                              "box": shot.params["box"], "spoken": "green"}]}
```
Rules for recipes: no global state between shots (a "label once per chapter" decision goes in the plan as a param); record
every text you draw in the returned `text` (D36 reads it, and reads numbers off made frames as a second net). Port
helpers from `doc_cut5.py`/`doc_ch6.py` into a kit module rather than exec-ing a whole old builder.

## Commands (one render process per command; two at once at most)

```bash
FE="python3 library/scripts/film_engine.py plan.json --builder doc_ch7.py --timeline timeline_ch7.json --out /tmp/ch7/render --media /tmp/ch7/media"
$FE plan                      # shot table, anchors and files checked, edit.resolved.json
STILLF=0.5,1.0 $FE stills     # frame sheet for Sam (A5), cached per shot
$FE render --budget 1500      # exit 3 = shots left: run it again in the next foreground call
$FE meta                      # chN_meta.json + cues.json
$FE stitch --audio mix.wav --frames   # picture.mp4, cut.mp4, cut_720p.mp4, f/%05d.jpg for D19-D25
python3 library/scripts/cut-scan.py /tmp/ch7/render/cut.mp4 --out /tmp/ch7/render/scan --meta ... --words ...   # 30 s, look at scan/sentences_*.jpg first
```
Keep `--out` under `/tmp` (survives a turn ending); background jobs do not. `--force S07` re-renders a shot whose
helper changed outside its deps.

## The mix script's part

Read the sound cues with `FE.load_cues(render_dir)` instead of typing times. Also write, next to the mix:
`voice_stem.wav` (the voice exactly as laid, from film time 0) and `joins.json` (every pause trim or splice, in the
stem's time). The gate then runs: `CUT=... WORDS=... BUILDER=doc_ch7.py,plan.json MIX=mix_ch7.py VOICE=voice_stem.wav JOINS=joins.json FACTCHECK=...csv doc-gate.sh ...` (plan.json in BUILDER so D32 sees the media files the rows name)

## Self-test

`library/scripts/engine_demo/test-film-engine.sh` (about a minute): caching, a line moving, a param change, a killed
render, the time budget, META and cues.
