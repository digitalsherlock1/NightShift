NIGHT SHIFT   /   DIGITALSHERLOCK    •    STORY EDITION

Play
Open NightShift_Stories.html in a recent browser. All game logic, artwork
and translations are local. The historical links require internet access.
The language selector stays available during investigations. Logs retain
codes and technical shorthand. Use English to check machine translations.
Progress uses local browser storage, which can be separate for each file path.
The 100 classic cases retain their daily shifts, XP and difficulty settings.
Story scores and progress are separate. Hints on the notebook locks are free.

Rebuild
From Dossier run python pack.py with Python 3.10 or newer.
This merges upload/base.html, the supplied classic game, with the new files.
The result appears beside this README. All files are UTF-8.

The original six episodes are in story. The 100 new episodes are in new.
Each chapter has four connected themes and one published source in urls.
Lines in scenes supply the 100 room locations, three ordered events and
epilogues. expand.py assembles the rooms, locks and seeded simulated clocks.
The new data uses more.json, sceneText.json and extras for localisation.
The published reports concern the shared theme, not the fictional people.
Technical IDs, times and quoted record labels may be in English.
The file story contains six blocks. The first row gives title, opening and
source context. Next come four rows with room name, narrative, question,
three answers and explanation. In room two the three answers are stored in
chronological or dependency order. In the other rooms the first is correct.
The interface shuffles them. The last row contains the three response steps.
The final six lines of phrases are the lock questions. See locks in pack.py
for expected answers. Keep technical IDs consistent across languages.
The file play contains JavaScript for the story interface and local saves.
The files style and art provide CSS and SVG illustrations. Sources are in sources.
The file bridge adds chapter-specific dialogue to classic room visits.

C++ and WebAssembly
The C++ story answer and scoring functions are in Dossier/story.cpp.
To recompile them using Zig 0.13.0, run in Dossier
zig cc -target wasm32-freestanding -nostdlib -Wl,--no-entry -Os story.cpp -o story.wasm
Then run python pack.py. The separate classic C++ reference is in Classic.
Rebuilding the new stories keeps the existing embedded classic binary.

Localisation
Phrases contains manual translations and corrections. The JSON dictionaries
include local machine-assisted translations using NLLB-200 distilled 600M
(Meta, CTranslate2 conversion by JustFrederik). No model is bundled.
Review technical wording with a native speaker before classroom assessment.
The fictional scenes are inspired by public incidents. The history links
document the real context. These are learning exercises, not forensic tools.
