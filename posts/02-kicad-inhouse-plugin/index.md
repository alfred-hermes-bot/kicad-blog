# KiCad: InHouse-Plug-in installieren
Human, Mistral Vibe (KI Assistent)
2026-11-28

Installiere das InHouse-Plug-in (InHouse Plug-in) mit seinen Bauteilen
(InHouse Components) und der InHouse-Vorlage (InHouse Template) über die
Plugin- und Content-Verwaltung (Plugin and Content Manager, PCM). Die
Pakete stammen aus der HTLinn Cloud.

## Voraussetzungen

- KiCad 10 ist installiert.
- Du hast die ZIP-Datei des InHouse-Pakets von [HTLinn
  Cloud](https://cloud.htlinn.ac.at/f/3704661) heruntergeladen.
- Die ZIP-Datei wurde nicht entpackt.

## Paket installieren

1.  Lade die ZIP-Datei über den oben genannten HTLinn-Cloud-Link
    herunter.
2.  Starte die KiCad-Projektverwaltung (KiCad Project Manager).
3.  Öffne über **Werkzeuge (Tools) → Plugin- und Content-Verwaltung
    (Plugin and Content Manager)** die PCM.

![Plugin- und Content-Verwaltung im
Werkzeuge-Menü](images/11-plugin-verwaltung.png)

4.  Wähle oben rechts **Aus Datei installieren (Install from file…)**.

![Plugin- und Content-Verwaltung – Aus Datei
installieren](images/12-plugin-von-datei.png)

5.  Wähle im Dateidialog die heruntergeladene ZIP-Datei aus. Entpacke
    sie nicht. Achte darauf, das Plugin in der **jeweils aktuellen
    Version** zu installieren – den Download der neuesten Version
    findest du immer unter [HTLinn
    Cloud](https://cloud.htlinn.ac.at/f/3704661).

![htl-inhouse-3.1.zip auswählen](images/13-plugin-zip.png)

6.  Die PCM prüft die Paketmetadaten und die Kompatibilität mit deiner
    KiCad-Version. Klicke zur Installation auf **Installieren
    (Install)**, falls ein Bestätigungsdialog angezeigt wird.
7.  Prüfe im Reiter **Installiert (Installed)**, dass *HTL InHouse*
    erscheint, und schließe das Plugin- und Content-Verwaltungsfenster
    (Plugin and Content Manager) danach.

![Reiter Installiert – HTL InHouse ist
installiert](images/14-plugin-installiert.png)

8.  Öffne den Leiterplatteneditor (PCB Editor) einmalig, damit die
    Bibliotheken und Vorlagen vollständig initialisiert werden.

    **Wenn du noch kein Projekt hast:** Lege zunächst in der
    KiCad-Projektverwaltung (KiCad Project Manager) ein neues Projekt
    an, ganz egal welche Vorlage du verwendest. Es wird nur benötigt, um
    einmalig den Leiterplatteneditor zu öffnen.

    Öffne anschließend den Leiterplatteneditor (PCB Editor) über das
    Projektfenster bzw. den entsprechenden Eintrag in der
    Werkzeugleiste.

    **Wenn du bereits ein Projekt hast:** Öffne es in der
    Projektverwaltung und starte den Leiterplatteneditor über das
    Projektfenster bzw. den entsprechenden Eintrag in der
    Werkzeugleiste.

    Schließe den Leiterplatteneditor danach wieder.

9.  Schließe alle geöffneten KiCad-Fenster und starte KiCad neu, um die
    Installation abzuschließen.

> [!IMPORTANT]
>
> ### Empfohlen für Einsteiger: Standard-Bibliotheken deaktivieren
>
> KiCad bringt tausende Symbol- und Footprint-Einträge mit, die sofort
> mitinstalliert und aktiviert sind. Als Einsteiger siehst du im Dialog
> **Symbol wählen (Choose Symbol)** dadurch hunderte ähnliche Bauteile –
> und verlierst leicht den Überblick. **Deaktiviere die
> KiCad-Standard-Bibliotheken und arbeitete ausschließlich mit der
> InHouse-Bibliothek.** Diese Einstellung ist besonders für Einsteiger
> dringend empfohlen.
>
> - Symbol-Bibliotheken deaktivieren
>
> 1.  Öffne den Schaltplaneditor (Schematic Editor).
> 2.  Wähle **Einstellungen (Preferences) → Symbolbibliotheken verwalten
>     (Manage Symbol Libraries)**.
> 3.  Entferne in der Spalte **Aktiv (Active)** das Häkchen bei **allen
>     Bibliotheken außer der InHouse-Symbolbibliothek (InHouse Symbol
>     Library)**.
> 4.  Bestätige mit **OK**.
>
> - Footprint-Bibliotheken deaktivieren
>
> 1.  Öffne den Leiterplatteneditor (PCB Editor).
> 2.  Wähle **Einstellungen (Preferences) → Footprint-Bibliotheken
>     verwalten (Manage Footprint Libraries)**.
> 3.  Entferne in der Spalte **Aktiv (Active)** das Häkchen bei **allen
>     Bibliotheken außer der InHouse-Footprint-Bibliothek (InHouse
>     Footprint Library)**.
> 4.  Bestätige mit **OK**.
>
> Im Dialog **Symbol wählen (Choose Symbol)** bzw. **Footprint wählen
> (Choose Footprint)** erscheinen danach nur noch die InHouse-Bauteile –
> übersichtlich und einheitlich.
>
> **Keine Sorge:** Die Standard-Bibliotheken werden dadurch nicht
> gelöscht, sie werden nur nicht mehr geladen. Setze das Häkchen in der
> Spalte **Aktiv (Active)** erneut, bringt du sie jederzeit zurück.
> Dieselben Dialoge nutzt du auch, um Bibliotheken zu priorisieren.

## InHouse-Vorlage testen

1.  Öffne die KiCad-Projektverwaltung (KiCad Project Manager).
2.  Wähle **Datei (File) → Neues Projekt aus einer Vorlage… (New Project
    from Template…)**.

![Datei-Menü – Neues Projekt](images/15-neues-projekt-menue.png)

3.  Im Dialog **Projektvorlagenauswahl (Template Chooser)** wähle bei
    **Benutzervorlagen (User Templates)** die Vorlage **InHouse** aus –
    die Standard-Vorlage für In-House-Boards an der HTL
    Anichstrasse, z. B. mit Mindest-Leiterbahnbreite 1 mm – und
    bestätige mit **OK**.

![Projektvorlagenauswahl – InHouse-Vorlage
wählen](images/16-vorlage-inhouse.png)

4.  Wähle als Speicherort **Dokumente \> KiCad \> Projekte** – lege dort
    ggf. mit **Neuer Ordner (New Folder)** den Ordner `Projekte` an.
    Dort gehört dein Projekt hin, dann findest du es später auch wieder.
5.  Gib den **Dateinamen** für das Projekt ein (z. B. `1.Projekt`) und
    lege es mit **Speichern (Save)** ab. Das Häkchen *“Ein neues
    Verzeichnis für das Projekt erstellen”* bleibt gesetzt.

![Neuer Projektordner unter Dokumente \> KiCad \> Projekte
anlegen](images/17-projekt-speichern.png)

Du hast jetzt Schaltplan (`.kicad_sch`) und Board (`.kicad_pcb`) in
einem Projekt – beide öffnest du direkt aus dem Projektmanager.

![Projektmanager mit frisch angelegtem
Projekt](images/18-projekt-angelegt.png)

6.  Doppelklicke die Datei `.kicad_sch` im Projektdateien-Baum (oder
    klicke auf **Schaltplaneditor (Schematic Editor)**) – schon bist du
    im Schaltplan, inklusive HTL-Zeichnungsblatt.

![Schaltplaneditor mit
InHouse-Zeichnungsblatt](images/19-schaltplaneditor.png)

Die Vorlage enthält die für die InHouse-Fertigung vorbereiteten
Projekteinstellungen. Bei einer erfolgreichen Installation erscheint der
Vorlageneintrag in der Vorlagenauswahl (Template Chooser).

> [!NOTE]
>
> ### Leiterplatte geht nicht ohne Projekt
>
> Der **Leiterplatteneditor (PCB Editor)** lässt sich erst starten, wenn
> ein Projekt geöffnet ist – sonst kommt nur der Hinweis *“Erstellen
> (oder öffnen) Sie ein Projekt, um eine Leiterplatte zu bearbeiten.”*
> Lege also erst ein Projekt an, z. B. mit der InHouse-Vorlage wie oben
> beschrieben.

## InHouse-Bauteile testen

1.  Öffne ein neues oder bestehendes Projekt.
2.  Starte den Schaltplaneditor (Schematic Editor).
3.  Wähle die Aktion zum Platzieren eines Symbols (Place Symbol).
4.  Öffne den Dialog **Symbol wählen (Choose Symbol)**.
5.  Prüfe, ob die InHouse-Symbolbibliothek (InHouse Symbol Library) in
    der Bibliotheksliste verfügbar ist.

Falls du die Footprint-Zuweisung prüfen möchtest, öffne anschließend den
Leiterplatteneditor (PCB Editor). Die InHouse-Footprint-Bibliothek
(InHouse Footprint Library) sollte ebenfalls in der
Bibliotheksverwaltung verfügbar sein.

## Hintergrund und Tipps

> [!TIP]
>
> ### Download vereinfachen: Nextcloud-Desktop-App
>
> Statt die ZIP-Datei jedes Mal im Browser herunterzuladen, installiere
> dir einmalig die
> [Nextcloud-Desktop-App](https://nextcloud.com/install/#install-clients)
> (Nextcloud Desktop Client) und melde dich mit deinem HTLinn-Konto bei
> `https://cloud.htlinn.ac.at` an. Die Dateien der HTLinn Cloud werden
> dann automatisch mit deinem Nextcloud-Ordner synchronisiert – immer
> auf dem neuesten Stand. Wähle die ZIP-Datei bei der Installation
> direkt aus diesem Ordner aus, ein separater Browser-Download entfällt.
>
> Die App ist auch für die Bibliotheken aus dem Beitrag [KiCad: Eigene
> Bibliotheken als Plug-in
> installieren](../03-kicad-bibliotheken-als-plugin/) nützlich.

## Nächste Schritte

- Nach der Installation stehen dir die InHouse-Bauteile und die
  InHouse-Vorlage in allen Projekten zur Verfügung.
- Die grundlegende Bedienung der PCM wird im Beitrag [KiCad: Plugin- und
  Content-Verwaltung](../10-kicad-pcm/) erklärt.
- Die dazu passenden Symbol- und Footprint-Bibliotheken installierst du
  wie im Beitrag [KiCad: Eigene Bibliotheken als Plug-in
  installieren](../03-kicad-bibliotheken-als-plugin/) beschrieben.

## InHouse-Plug-in aktualisieren

Lade die aktuelle ZIP-Datei über den HTLinn-Cloud-Link herunter und
installiere sie über **Werkzeuge (Tools) → Plugin- und
Content-Verwaltung (Plugin and Content Manager) → Aus Datei installieren
(Install from file…)**. Wähle die ZIP-Datei unausgepackt aus und
bestätige die Aktualisierung. Schließe danach die PCM und starte KiCad
neu.
