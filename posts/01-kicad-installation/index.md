# KiCad 10 installieren – Schritt für Schritt
Human, Mistral Vibe (KI Assistent)
2026-11-24

KiCad 10 ist die aktuelle stabile Version (Stand September 2026). Hier
führen wir dich durch die Installation auf allen drei Betriebssystemen –
inklusive der ersten Startvorbereitung.

## Schritt 1: Download

Gehe auf die offizielle Download-Seite <https://www.kicad.org/download/>
und wähle dein Betriebssystem. **Nimm die stabile Version (10.0.x),
nicht die Nightly-Builds** – die sind nur für Tester gedacht.

> [!WARNING]
>
> ### Immer vom offiziellen Server laden
>
> Downloade KiCad ausschließlich von kicad.org. Inoffizielle
> Spiegelserver können veraltete oder veränderte Pakete enthalten.

![Download-Seite auf kicad.org – wähle dein
Betriebssystem](images/01-downloadseite.png)

Bei der Auswahl des Mirrors (Download-Server) ist es egal, welchen du
nimmst – die Dateien sind identisch. Wähle einfach einen Server in
deiner Nähe.

![Mirror-Auswahl auf der Download-Seite](images/02-mirror.png)

## Schritt 2: Windows (10/11)

1.  Lade den **Windows-Installer** (64-bit) als `.exe` herunter.
2.  **Doppelklick** auf die Datei – Windows fragt ggf. nach einer
    Freigabe (“Dieser App erlauben, Änderungen vorzunehmen”) → **Ja**.
3.  Der Installer öffnet sich. Wähle die Sprache (z. B. Deutsch) und
    akzeptiere die **GPLv3-Lizenz** – die du übrigens tatsächlich lesen
    kannst, weil sie keine versteckten Klauseln hat.
4.  Bei der Frage **“Für wen soll KiCad installiert werden?”** wähle
    **“Für jeden, der diesen Computer benutzt (alle Benutzer)”** – so
    ist KiCad für alle Konten auf dem Rechner verfügbar.

![Installationsbereich im Windows-Installer – alle Benutzer
wählen](images/05-install-benutzer.png)

5.  **Komponentenauswahl:** Standardmäßig wird alles installiert,
    inklusive der offiziellen Bibliotheken und Support-Pakete für
    3D-Modelle. Für Einsteiger: Standard lassen. ![Komponentenauswahl im
    Windows-Installer](images/03-KomponentenAuswahl.png)
6.  Zielordner bestätigen (Standard: `C:\Program Files\KiCad\10.0`),
    **Install** klicken, kurzer Warte-Vorgang, **Finish**.

![Fertigstellen des Windows-Installers – KiCad 10.0.8
starten](images/06-install-fertigstellen.png)

## Schritt 3: macOS

1.  Lade die **`.dmg`-Datei** von kicad.org (Apple Silicon oder Intel,
    je nach Mac).
2.  Doppelklick auf die `.dmg` – das Fenster mit dem KiCad-Icon
    erscheint.
3.  **Ziehe das KiCad-Icon in den Programme-Ordner.**
4.  Erster Start: macOS blockiert ggf. Apps “von einem nicht überprüften
    Entwickler” (KiCad wird ordnungsgemäß signiert – falls trotzdem eine
    Meldung kommt: Systemeinstellungen → Sicherheit → **Trotzdem
    öffnen**).

## Schritt 4: Linux

### Ubuntu / Debian (und Derivate)

Das offizielle KiCad-Team pflegt ein stabiles PPA:

``` bash
sudo add-apt-repository ppa:kicad/kicad-10.0-releases
sudo apt update
sudo apt install kicad
```

### Fedora

``` bash
sudo dnf install kicad
```

### Arch Linux

``` bash
sudo pacman -S kicad
```

## Schritt 5: Erster Start – Einrichtungsassistent

Beim ersten Start fragt KiCad in einem kleinen Assistenten nach
Grundeinstellungen – drei Fenster, jeweils mit **Weiter \>** durchgehen:

1.  **Konfiguration:** Hier kannst du *Mit Standardeinstellungen
    starten* wählen. Für die ersten Projekte völlig ausreichend.

![Einrichtungsassistent – Konfiguration: Mit Standardeinstellungen
starten](images/07-erster-start-konfiguration.png)

2.  **Bibliotheken:** *Mit integrierten KiCad-Bibliotheken beginnen* –
    die offiziellen Bibliotheken sind bei der Installation schon dabei.

![Einrichtungsassistent – Bibliotheken: integrierte
KiCad-Bibliotheken](images/08-erster-start-bibliotheken.png)

3.  **Aktualisierungen & Datenschutz:** Die Voreinstellungen (auf
    Aktualisierungen prüfen, keine anonyme Datenerfassung) kannst du so
    lassen – dann **Fertigstellen**.

![Einrichtungsassistent – Aktualisierungen &
Datenschutz](images/09-erster-start-updates.png)

Danach lädt KiCad die Pakete – die Fortschrittsanzeige läuft unten
rechts (z. B. *Lade Footprint-Bibliotheken*). Warten, bis das fertig
ist, bevor du weiterarbeitest.

![KiCad-Projektmanager beim Laden der
Footprint-Bibliotheken](images/10-pakete-laden.png)

## Schritt 6: Projekt anlegen

1.  Starte **KiCad** (Windows: Startmenü; macOS: Programme; Linux:
    `kicad &`).
2.  Der Projektmanager begrüßt dich – ohne Login, ohne Aktivierung,
    direkt einsatzbereit.
3.  **Datei → Neues Projekt…**, Name vergeben (z. B. `blinkende-led`),
    Speicherort wählen.
4.  Du hast jetzt Schaltplan (`.kicad_sch`) und Board (`.kicad_pcb`) in
    einem Projekt – beide öffnest du direkt aus dem Projektmanager.

![Projektmanager mit frisch angelegtem
Projekt](images/04-projekt-angelegt.png)

> [!TIP]
>
> ### An der Schule: InHouse-Vorlage
>
> Statt eines leeren Projekts arbeiten wir an der Schule mit dem
> **InHouse-Plugin** samt Projektvorlage. Wie du das Plugin installierst
> und dein erstes Projekt mit der InHouse-Vorlage anlegst, erfährst du
> im Beitrag [KiCad: InHouse-Plug-in
> installieren](../02-kicad-inhouse-plugin/).

> [!TIP]
>
> ### Tipp: Englisch behalten
>
> Da die englischen Begriffe in Tutorials und Foren üblich sind, ist es
> oft einfacher, die englische Oberfläche zu nutzen. Du kannst jederzeit
> unter **Einstellungen → Sprache** wechseln.

## Schritt 7: Sprachpaket (optional)

Falls KiCad nicht auf Deutsch startet: **Einstellungen → Sprache →
Deutsch**, anschließend KiCad neu starten. Die Übersetzungen kommen
direkt mit dem Installer.

## Troubleshooting

> [!NOTE]
>
> ### Häufige Fehler
>
> - **Windows:** Installer bricht ab → als Administrator ausführen.
> - **macOS:** “App ist beschädigt” →
>   `xattr -cr /Applications/kicad.app` im Terminal ausführen (passiert
>   selten beim offiziellen Download).
> - **Linux:** PPA-Fehler → Distribution prüfen; auf Debian ggf. das
>   offizielle KiCad-Repository verwenden.

## Nächste Schritte

Jetzt, wo KiCad läuft, kannst du direkt loslegen: Öffne die
mitgelieferten Demoprojekte unter `Datei → Demoprojekt öffnen` – oder
wirf einen Blick auf die offizielle Dokumentation:
<https://docs.kicad.org>

Viel Erfolg beim ersten eigenen Board!
