---
layout: default
title: Efmoroctocog Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 43
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Efmoroctocog Alfa: vorhergesagte neue Indikation Pseudo-von-Willebrand-Syndrom (pseudo-von Willebrand disease) (Evidenzstufe L5). Ursprüngliche Indikation: Behandlung und Prophylaxe von Blutungen bei…"
monitor_inn: "efmoroctocog alfa"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Efmoroctocog Alfa
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **9** 
{: .fs-6 .fw-300 }

---

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmazeutischer Bewertungsbericht

</div>

## Efmoroctocog alfa: Von Hämophilie A zu Pseudo-von-Willebrand-Syndrom
{: .text-alpha }

---

## Zusammenfassung

Efmoroctocog alfa ist ein rekombinanter Faktor-VIII-Fc-Fusionsproteinwirkstoff. Die Schweizer Zulassungen zur Behandlung und Prophylaxe von Blutungen bei Hämophilie A und deren Status zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Das Computermodell TxGNN sagt unter anderem eine mögliche Wirksamkeit beim Pseudo-von-Willebrand-Syndrom (Rang 1) voraus. Diese Vorhersage beruht ausschliesslich auf einem Modellwert; klinische Studien oder Literatur liegen nicht vor, und der mechanistische Zusammenhang ist schwach.

<!-- review:begin ch-lic-20261201e-efmoroctocog_alfa-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Efmoroctocog alfa ist ein rekombinanter Faktor-VIII-Fc-Fusionsproteinwirkstoff, der in der Schweiz zur Behandlung und Prophylaxe von Blutungen bei Hämophilie A zugelassen ist.“ Feste Angabe, dass das Arzneimittel in der Schweiz zugelassen bzw. im Handel ist, entfernt (Prüfung 2026-12-01), weil sich der Zulassungsstatus mit den wöchentlich aktualisierten Swissmedic-Daten ändern kann; Zahl und Status der Zulassungen stehen in der Kurzübersicht und in der Tabelle bei den Marktinformationen. Die übrigen Angaben des Satzes bleiben unverändert. Quelle: [Swissmedic – Zugelassene Arzneimittel HAM / Zugelassene Packungen HAM (Verzeichnisse Humanarzneimittel)](https://www.swissmedic.ch/de/therapeutic-products-lists-data/listen-und-verzeichnisse/verzeichnisse-humanarzneimittel.html).

<!-- review:end ch-lic-20261201e-efmoroctocog_alfa-1 -->

---

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Behandlung und Prophylaxe von Blutungen bei Patienten mit Hämophilie A |
| Vorhergesagte neue Indikation | Pseudo-von-Willebrand-Syndrom (pseudo-von Willebrand disease) |
| TxGNN-Vorhersagewert | 1,0000 |
| Evidenzniveau | L5 (nur Modellvorhersage, keine tatsächlichen Studien) |
| Marktstatus Schweiz | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Abwarten |

---

## Warum ist diese Vorhersage plausibel?

Efmoroctocog alfa ist ein rekombinantes Faktor-VIII-Präparat mit deletierter B-Domäne, das an einen Fc-Teil gekoppelt ist. Es ersetzt fehlenden Faktor VIII bei Hämophilie A. Der ursprüngliche Wirkmechanismus ist in den für diesen Bericht zusammengestellten Daten nicht hinterlegt, was die mechanistische Analyse einschränkt.

Das Pseudo-von-Willebrand-Syndrom (plättchentypisches VWS) entsteht durch eine Funktionsgewinn-Mutation im Thrombozyten-Rezeptor GPIbα. Dadurch bindet der von-Willebrand-Faktor (VWF) verstärkt an Thrombozyten, hochmolekulare VWF-Multimere gehen verloren, und es kommt zu einer Thrombozytopenie. Der Grunddefekt liegt also in den Thrombozyten und im VWF, nicht in einem Faktor-VIII-Mangel.

Eine zusätzliche Gabe von Faktor VIII könnte theoretisch nur helfen, wenn die Faktor-VIII-Spiegel sekundär erniedrigt sind. Der mechanistische Zusammenhang ist daher als schwach einzustufen. Der hohe TxGNN-Wert ist eine reine Modellvorhersage und wahrscheinlich durch die Nähe im Netzwerk der Blutungserkrankungen bedingt, nicht durch eine pharmakologische Begründung.

### Weitere vorhergesagte Indikationen

Die weiteren Vorhersagen sind überwiegend mechanistisch nicht gestützt, da die zugrunde liegenden Defekte meist die Thrombozyten betreffen:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Evidenz | Einschätzung |
|---|---|---|---|---|
| 2 | Primäre Thrombozyten-Freisetzungsstörung | 1,0000 | L5 | Thrombozytärer Funktionsdefekt; kein plausibler Mechanismus |
| 3 | Glanzmann-Thrombasthenie | 1,0000 | L5 | Defekt des Integrins αIIbβ3; Faktor VIII nicht limitierend |
| 4 | Scott-Syndrom | 0,9997 | L5 | Fehlende prokoagulatorische Oberfläche; Faktor-VIII-Gabe stellt diese nicht wieder her |
| 5 | Erworbener Gerinnungsfaktormangel | 0,9995 | L5 | Mechanistisch plausibelste Option, aber heterogen; bei erworbener Hämophilie neutralisieren Autoantikörper den Faktor VIII |
| 6 | Blutungsneigung durch Kollagenrezeptor-Defekt | 0,9992 | L5 | Thrombozyten-intrinsischer Defekt; keine Grundlage |
| 7 | Blutungsstörung bei konstitutioneller Thrombozytopenie | 0,9992 | L5 | Ursache sind Thrombozytenzahl oder -funktion |
| 8 | Fetale und neonatale alloimmune Thrombozytopenie | 0,9984 | L5 | Faktor VIII spielt keine Rolle in der Pathophysiologie |
| 10 | Thrombotisch-thrombozytopenische Purpura | 0,9972 | L5 | Möglicherweise Sicherheitsrisiko (erhöhte Thromboseneigung), kein plausibler Nutzen |

---

## Klinische Studien

Derzeit keine verwandten klinischen Studien registriert.

---

## Literaturbelege

Derzeit keine verwandte Literatur verfügbar.

---

## Marktinformationen Schweiz

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Kategorie (Heilmittelcode) | Anwendungsgebiet (Swissmedic) | Status |
|------|------|------|------|------|
| 65843 | Elocta 250 I.E., Pulver und Lösungsmittel zur Herstellung einer Injek… (+7 weitere Bezeichnungen) | Biotechnologikum | Behandlung und Prophylaxe von Blutungen bei Patienten mit Hämophilie A | Gültig |

Quelle: Swissmedic – Zugelassene Packungen und Zugelassene Arzneimittel (Humanarzneimittel); Produktname, Kategorie und Anwendungsgebiet im Wortlaut der Swissmedic-Listen. „Erloschen“: Gültigkeitsdauer der Zulassung abgelaufen oder in den aktuellen Swissmedic-Listen nicht mehr aufgeführt.

<!-- licenses:end -->

Zulassungsinhaberin: Swedish Orphan Biovitrum AG.

---

## Sicherheitshinweise

Für Warnungen und Kontraindikationen liegen in den zusammengestellten Daten keine Angaben vor. Zu Arzneimittelwechselwirkungen wurden keine Einträge gefunden.

Bitte beachten Sie die Fachinformation für Sicherheitsinformationen.

Aus mechanistischer Sicht ist bei der thrombotisch-thrombozytopenischen Purpura (Rang 10) zu beachten, dass eine Faktor-VIII-Gabe die prokoagulatorische Aktivität erhöhen und damit theoretisch das Thromboserisiko steigern könnte.

---

## Fazit und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
- Die Vorhersage für das Pseudo-von-Willebrand-Syndrom beruht allein auf einem Modellwert (L5) ohne Studien oder Literatur, und der Grunddefekt liegt in den Thrombozyten und im VWF, nicht im Faktor VIII.
- Einzig der erworbene Gerinnungsfaktormangel (Rang 5) und die Hämophilie A mit Gefässanomalie (Rang 9) sind als Forschungsfragen denkbar, bedürfen aber zunächst einer genauen Definition der Untergruppen.

**Um fortzufahren, wird Folgendes benötigt:**
- Die Warnhinweise und Kontraindikationen aus der Swissmedic-Fachinformation (blockierende Datenlücke für die Sicherheitsprüfung).
- Der Wirkmechanismus des Arzneimittels aus DrugBank, um den mechanistischen Zusammenhang besser zu beurteilen.
- Eine Literatur- und Studienrecherche zu den Indikationen mit der höchsten mechanistischen Plausibilität (erworbener Faktor-VIII-Mangel, Hämophilie A mit Gefässanomalie).
- Eine klare Krankheitsdefinition für diese beiden Indikationen, einschliesslich der Abgrenzung zu Subtypen des von-Willebrand-Syndroms.
- Die Prüfung der Darreichungswege (Routenkompatibilität), die bisher offen ist.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (Swissmedic-Liste der zugelassenen Packungen) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-01 | „in der Schweiz zugelassen／im Handel“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [Swissmedic – Zugelassene Arzneimittel HAM / Zugelassene Packungen HAM (Verzeichnisse Humanarzneimittel)](https://www.swissmedic.ch/de/therapeutic-products-lists-data/listen-und-verzeichnisse/verzeichnisse-humanarzneimittel.html) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

