# Lab of Wonders – Projektstand für spätere Sessions

Stand: 2026-12-12. Dieses Dokument soll reichen, um in einer neuen Session ohne Vorwissen weiterzuarbeiten.

## 1. Arbeitsregeln (vom Besitzer vorgegeben)

- **Sprache:** Mit dem Besitzer auf **Deutsch** kommunizieren. **Code-Kommentare und Erklärungen auf Deutsch** (der Besitzer lernt dabei), **UI-Texte im Spiel auf Englisch**.
- Bei Code immer hilfreiche Erklärungen im Code **und** in der Antwort liefern.
- Spiel-Prinzipien: reines Idle-Game (kein Klick-Button), **streng gewinnbar**, runde Preisdekaden, **nichts zufällig variieren** (Mechanik deterministisch; Zufall nur für Optik).
- Der Autopilot macht ab dem 3. Breakthrough auch Finetuning, Particle Accelerator und Publish.
- Aufgeräumte UI: nichts über-erklären (Erklärungen gehören in "How to Play" oder in Tooltips), Icons nur wo sie etwas identifizieren (Generatoren, Achievement-Kacheln), sonst Worte.
- **Ehrlich berichten:** Was per Bot/Screenshot gemessen wurde und was nicht von Hand gespielt wurde, klar trennen. Bot-Tests laufen mit Software-WebGL – die Leistung auf echten GPUs ist unbekannt.
- Bei grundlegenden Spieländerungen den **Guide** (`flowchart.html`) aktualisieren (Changelog-Eintrag in `tools/gen_guide.py`).
- Keine privaten Daten (E-Mail, Spielstände) in Dateien, Repos oder externe Dienste schreiben. Keine Spielstände einchecken (`save_*.txt` bleibt lokal).
- Berechtigungen, die verweigert wurden, nicht umgehen; nur selbst gestartete Prozesse beenden.

## 2. Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | Das gesamte Spiel (~4350 Zeilen, Vanilla HTML/CSS/JS + WebGL). Speicher: `localStorage`-Key `labor_der_wunder_v1`. |
| `flowchart.html` | Leitfaden + Flowcharts + Changelog. **Generiert** von `tools/gen_guide.py` – nicht von Hand ändern. |
| `proto_crystal.html` | Eigenständiger Prototyp Atom vs. Kristall (Entwurfsstand; der Kristall im Spiel ist die weiterentwickelte Fassung). |
| `tools/` | Testskripte (Playwright/Node) und Guide-Generator, siehe Abschnitt 6. |

Veröffentlicht wird als claude.ai-Artifact (nur über das Artifact-Tool, nicht aus dem Repo):
- Spiel: Slug `639cb628-5ba3-43dc-b9bd-7231e521be85`, https://claude.ai/artifact/DJRzhEnwww7jAfBNNa96AQ
- Guide: Slug `d727282d-d4fb-4494-8205-ade9a4242bf4`, https://claude.ai/artifact/TZwmU2N4KPSNvJMf4dFTBy
- Prototyp: Slug `8addd683-36f3-47c1-b5bd-33996ef62732`
- Zuletzt veröffentlichte Versionen (Stand dieses Dokuments): Spiel `1797089105-4c21`, Guide `1797089106-fbe5`. Zum Veröffentlichen immer die aktuelle `base_version` mit `get_artifact` holen. Nur veröffentlichen, wenn alles stimmig ist (`publish_files`, `as: index.html`).

## 3. Spielaufbau (Kurzüberblick)

**Kernschleife:** 8 Generatoren-Stufen (Quark → Strong Force → Electron → Proton → Neutron → Coulomb Force → Atom → Molecule), jede produziert die darunter; Quark produziert Energy. Je 10 gekaufte Stück einer Stufe: Produktion × **Milestone-Basis** (`msBase()` = `ECO.ms` (2) + φ-Bonus + passiver Breakthrough-Zuschlag `passBase()`). Zusätzlich: **Time Warp** (Spielgeschwindigkeit), **Finetuning** (Reset des Laufs mit Faktor, gestaffelt je Generator wie in Antimatter Dimensions), **Particle Accelerator**, **Energy Wall** (`WALL_ON` ist derzeit `false`).

**Limit:** Energy-Grenze **1.79e308** (`CAP_W`, `CAP_LG`). Auch Inspiration/Eternity-Punkte sind bei 1.79e308 gedeckelt (`INSP_CAP`). Nach **Break Infinity** zählt Energy per Logarithmus (`S.lgW`) darüber hinaus weiter und liefert mehr Inspiration.

**Prestige-Ebenen** (`LAY`, Index = `S.cnt[l]`, `S.pts[l]`): 0 Breakthrough (Inspiration, Baum), 1 Paradigm, 2 Nobel Prize, 3 Big Bang, 4 Eternity. `prestige(l)` erhöht `S.cnt[l]` vor dem Formel-Reset. `S.cyc[0]` = Laufzeiten der letzten ≤4 Breakthroughs (Sekunden), `lastRuns(n)`.

**Formel-Labor (Nebenspiel):** φ wird mit Variablen (c₁, c₂, r, q, s, t, u, v) aufgebaut; **Publish** setzt zurück und gibt einen Bonus. φ̇-Grundrate `formBase()` = 0.03 + 0.005 je Breakthrough ab dem 3. (`FORM_START_BT0 = 3`, höhere Stufen über `FORM_START_RATE`). Wird mit jedem Breakthrough zurückgesetzt (`FORM_KEEP = 0`), Ausgleich durch Gratis-Startlevel (`FORM_SC = 0.25`, r +0.1 je Breakthrough). Ab dem 20. Breakthrough bleibt das Labor erhalten.

**Inspirations-Baum:** `TREE[0]`, in 4 Spalten × 6 Zeilen (Start, Generators, Energy, Inspiration) – siehe `COLS0` in `buildLayers()`. `i20` = Break Infinity (keine Kachel, Karte `#brkCard` im Challenges-Tab). Break Infinity verlangt alle 9 Challenges (`chalNeed()`).

**Weiteres:** Challenges (`CHAL`, 9 + Ewigkeits-Challenges), Research (Culture, Field of study), Institute (Team, Projekte), Fractures (nach Break Infinity), Achievements (152, `ACH_ROWS`/`ACH_STAGES`, Migration über `ACH_V3` und `S.flags.achV4` **per Name** – Namen deshalb nie ändern), Automation (Autopilot mit Stufen je Ebene), Stats (General/Breakthroughs/Layers), How to Play (`HOW`).

**Zentrale Stellschrauben:** `ECO` (Frühphase, Formel, Erfolge), `WP`, `PASS`, `CHAL`, `AP_*` (Autopilot-Zeitkonstanten). Balance-Ziel: erster Lauf bis 1.79e308 ca. 4,5–5,5 h; Bot-Messung aktuell **265 min**, Folgeläufe ca. 128, 92, 56, 38, 27 min.

## 4. UI-Stand (2026-12)

- Topbar: Marke "LAB OF WONDERS"; drei große Währungen **Energy**, **φ**, **Inspiration** (jeweils mit "/ sec"; Inspirations-Rate `inspRate()` liefert derzeit 0, Platzhalter); Chips rechts für Paradigms / Nobel Points; Fracture-Splitter nach Break Infinity.
- Rechts senkrechte Tab-Leiste (kompakt, alle Tabs passen bei 720p), unten dünner Zielbalken (`goalFrac0()`, setzt bei Finetuning zurück).
- Unten mittig Karten Finetuning / Accelerator (`#sideCards`).
- **Emoji-Ersatz:** Alle Emojis im Text werden von `emoHook()` automatisch in gezeichnete SVG-Bilder getauscht; per CSS (`.ei{display:none!important}`) sind sie überall ausgeblendet **außer** bei Generatoren im Lab und in den Achievement-Kacheln. Emojis ohne Bild werden entfernt (`EMO_STRIP`). Neue UI-Texte also ruhig ohne Emojis schreiben.
- Tooltips: Spielstil-Tooltips (`initGTip`, Text in `data-tip` über `setTip`); Attribut `title` wird automatisch übernommen.
- **Minimal-Modus** (Options → Display): schaltet Hintergrundszene, Lichteffekte, Collision-Animation und UI-Animationen ab; im Lab erscheint ein **Overview-Panel** (Zellen in `OV`, `ovUpdate()`), die Finetuning/Accelerator-Karten wandern dorthin. Klasse `body.mini`.
- Responsiv geprüft bei 1280×720, 1366×768, 1536×864, 1920×1080, 2560×1440, 1024×768, 768×1024, 390×844; Achievements 2/4/8 Spalten je Breite.
- Options sind gruppiert (Display / Game / Sound / Saving).

## 5. Hintergrundszene

- WebGL-Atomszene (Shader in `const GLSL`, Canvas `#viz3d`) + 2D-Overlay `#viz` (Photonen, Ringe, Blitz, Wackeln). Szenenstufe je Ebene: `vizStage()` (0 Atom, 1 Planeten, 2 Galaxie, 3 Singularität, 4 Unendlichkeit; nach Break Infinity ist Stufe 4 erzwungen).
- **Kristall-Hintergrund** (`CRY`, `crysFrame`, Canvas `#crys`): ersetzt das Atom in Stufe 0, wenn die Läufe schnell werden (Option Options → Display → *Lab background* = Auto/Atom/Crystal; Auto: Durchschnitt der letzten 3 Breakthroughs < 900 s an, > 1500 s aus). Klassisches **Zwei-Atom-Gitter** (Schachbrett, Sorte A türkis/groß, Sorte B bernstein/klein), "endlos" durch Nebel + wenige abklingende Tiefenebenen, Neigung 0.42 rad, Drehung 0.025 rad/s. Breakthroughs heizen langsam auf (`CRY.heat`, Halbwertszeit 5 s) und lösen höchstens alle 1.2 s eine Welle aus (damit es nicht stroboskopisch wird).
- **Spezialereignisse** laufen auf demselben Zeitplan wie beim Atom (`evPlan(t)`, 30-s-Slots, ≤16 s lang): 1 Gast, 2 Photon, 3 Phonon/Leerstelle/Scherung (Variante `floor(n/6)%3`), 5 Rabi, 6 Tunneln, 7 Spin-Flip, 8 Paarbildung. `S.st.evSeen[ty]` wird gesetzt, wenn ein Ereignis ≥ 7 s gesehen wurde (Achievements Tunnel Vision, Spin Doctor, Rabi Rider, Antimatter!, Full Programme); "Heating Up" über `VIZ.pwr`/`CRY.heat`.
- Testhaken: `window.__tFix` (Zeit festhalten), `__tOff` (vorspulen), `__pwDbg`, `__casc`, Konsole `__lag` (Ruckel-Protokoll, Bilder > 250 ms).
- Offene Idee: nach Break Infinity wird Stufe 4 gezeigt, ein "wieder unruhiger" Kristall ist so nicht möglich (Entscheidung beim Besitzer: Kristall bekommt eigene Unruhe oder Fraktal-Szene bleibt).

## 6. Tests (in `tools/`, Playwright + Node)

Aufruf aus dem Repo-Ordner, z. B. `NODE_PATH=$(npm root -g) node tools/pe.js`. Bildschirmfotos landen im aktuellen Ordner. Spiel-Pfad per `GAME_DIR` überschreibbar (Standard `file:///home/user/lab-of-wonders`). Für WebGL in der Cloud-Umgebung nötig: `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`.

| Skript | Zweck / Soll-Ergebnis |
|---|---|
| `pe.js` | Seitenfehler – muss "Fehler: keine" ausgeben |
| `cs.js` | Shader-Fehler – `| grep -ci error` muss 0 sein |
| `real.js '{"d":20,"f":30,"sm":1,"ak":4}'` | Bot-Lauf 1 – derzeit ca. 265 min bis 1.79e308 |
| `multi.js '{"n":6}'` | Mehrere Läufe: 266, 130, 93, 56, 38, 27 min |
| `mig.js`, `mig4.js` | Achievement-Migration (erwartet == geladen; "Twenty Tunings" wurde absichtlich zu "Thirty Tunings") |
| `cap3.js`, `cap4.js` | Break-Infinity-Verhalten, Eternity-Gewinn ab 1.79e308 |
| `tabs.js`, `res.js`, `res2.js` | Screenshots aller Tabs / mehrere Auflösungen, Prüfung auf horizontales Scrollen |
| `crys.js`, `crv.js`, `sw.js` | Kristall: Ereignisse per `__tFix`, Moduswechsel Auto/Atom/Crystal |
| `mini.js`, `mini2.js` | Minimal-Modus (Layout, Karten wandern, Rückschalten) |
| `emo.js` | listet Emojis je Tab; `ms.js`: Milestones-Tooltip |
| `gen_guide.py` | erzeugt `flowchart.html`; neue Changelog-Einträge direkt nach `changes=[` als `('2026-12-12','Kategorie','Text'),` |

Bot-Skripte, die einen Lauf abschließen, nutzen die Schwelle `lgNow() >= 308.24` (Energy 1.79e308 = lg 308.253).

## 7. Arbeitsweise für Änderungen

- Änderungen per Python-Patch mit `rep(alt, neu)` und `assert count == 1`, danach `pe.js`, `cs.js`, passende Bot-/Screenshot-Tests.
- Nach CSS-Änderungen Klammern prüfen und Screenshot ansehen; GLSL-Änderungen über JSON-Laden/Speichern.
- Ablauf: ändern → testen → Guide-Changelog ergänzen und `gen_guide.py` laufen lassen → Spiel und Guide veröffentlichen → Ergebnis ehrlich berichten (Bot-gemessen vs. nicht von Hand gespielt).
- Backups vor großen Umbauten als Kopie anlegen (im Scratchpad, nicht im Repo).

## 8. Offene Punkte / Ideen

- Toasts und Milestones-Zeilen sprachlich durchsehen; Overview-Panel eventuell auch auf anderen Tabs als schmale Zeile.
- Inspiration pro Sekunde (`inspRate`) ist ein Platzhalter (0).
- Kristall nach Break Infinity (siehe Abschnitt 5).
- Leistung auf echter Hardware unbekannt: bei Ruckeln `__lag` aus der Konsole anfordern.
- `/restyle`-Skill (`thewyattbrocato/generated-ui-restyle`) konnte nicht installiert werden (Repo nicht gefunden); wartet auf den Besitzer.
