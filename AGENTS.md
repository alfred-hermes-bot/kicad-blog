# Formatierungsvorgaben für den KiCad-Blog

Diese Vorgaben gelten für alle Beiträge unter `posts/`. Fachliche Grundlage
für Einheiten und Größen: ISO 80000-1:2022 (Österreich: ÖNORM EN ISO
80000-1:2023), wie im
[MTRS-Skript, Abschnitt 1.1.1 „Klammern"](https://lg-eng.github.io/MTRS-Skript/Messtechnik/01.01_Einfuehrung.html#sec-mt-klammern).

## Einheiten und Größen (ISO 80000-1)

- **Keine eckigen Klammern um Einheiten.** `U [V]` ist falsch – die eckige
  Klammer ist der Einheitsoperator auf Größen (`[U] = V` ist zulässig,
  `[V]` nicht).
- **Fließtext:** Zahl, Leerzeichen, aufrechte Einheit – `U = 10 V`,
  `t = 5 µs`, `1 kΩ`. Nie `10V` oder `10 V.` mit fehlendem Leerzeichen.
- **Tabellenköpfe und Achsenbeschriftungen:** die Form „Größe in Einheit“ –
  `U in V`, `t in µs`, `U(A) in V`. Diese Form wird durchgängig verwendet
  (auch in Diagramm-Skripten), nicht die Quotientenform `U/V` und nie
  `U [V]`.
- **Dezimaltrennzeichen:** Komma (deutsche Konvention) – `1,56 V`,
  `0,80 V`. In Code und Codeblöcken gilt weiterhin der Punkt.
- **Vorsätze so wählen, dass der Zahlenwert zwischen 1 und 999 liegt:**
  `10 V` statt `0,01 kV`, `20 ns` statt `0,02 µs`.
- **Variablen kursiv, Einheiten aufrecht** (in Matplotlib-Beschriftungen:
  `$U$ in V` bzw. kursiver Variablenname, aufrechte Einheit).

## Beiträge anlegen

- Ein Beitrag = ein Ordner `posts/NN-slug/` mit `index.qmd` und `images/`.
  `NN` ist die fortlaufende Ordnernummer (nächste freie Nummer), unabhängig
  von der Anzeigereihenfolge.
- Die Anzeigereihenfolge steuert ausschließlich `order:` im Frontmatter
  (Dezimalwerte erlaubt, z. B. `5.6`).

## Frontmatter

```yaml
---
title: "Titel des Beitrags"
author: ["Human", "Mistral Vibe (KI Assistent)"]
order: NN
date: JJJJ-MM-TT
categories: [Stichwort, ...]
description: "Ein bis zwei Sätze Zusammenfassung für die Blogliste."
---
```

## Schritte in Schritt-für-Schritt-Anleitungen

- Schritte sind **eigene Absätze**, keine Markdown-Nummerierung (`1.` am
  Zeilenanfang ist zu vermeiden).
- Format: fette Nummer, dann fett gesetztes erstes Wort (Verb bzw.
  Schrittname), dann der Rest im normalen Satzfluss:

  ```markdown
  **1.** **Öffne** den Schaltplaneditor (Schematic Editor).

  **2.** **Wähle** **Datei (File) → Neues Projekt aus einer Vorlage…**.
  ```

- Zwischen den Schritten steht eine Leerzeile.

## Bilder

- Bilder liegen in `posts/NN-slug/images/` und werden relativ eingebunden:
  `![Alt-Text](images/dateiname.png)`.
- Jedes Bild erhält einen sprechenden Alt-Text; für komplexe Abbildungen
  zusätzlich `{fig-alt="…detaillierte Beschreibung…"}`.
- Vergrößerbare Vektorgrafiken als `.svg` einbinden.

## Callouts

```markdown
::: callout-tip
## Titel des Callouts
Inhalt…
:::
```

- Typen: `callout-tip`, `callout-note`, `callout-warning`,
  `callout-important`.
- Jeder Callout hat eine `##`-Überschrift als Titel.

## Querverweise

- Verweise auf andere Beiträge mit absolutem Pfad:
  `[Titel](/posts/NN-slug/)`.
- Der Slug eines Beitrags ändert sich nicht nachträglich – Querverweise
  bleiben stabil.

## Sprache und Stil

- Deutsch, Du-Form.
- Fachbegriffe beim ersten Auftreten mit englischer Entsprechung in
  Klammern: „Schaltplaneditor (Schematic Editor)“.
- Tastenkürzel und Menüpfade fett: **Einstellungen → Sprache**, **A**.
- Code, Dateinamen und Symbole als Inline-Code: `kicad_sch`, `74LS00`.

## Validierung

- Vor dem Abschluss `quarto render` ausführen – der Build muss fehlerfrei
  durchlaufen.
