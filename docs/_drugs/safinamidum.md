---
layout: default
title: Safinamidum
parent: Nur Modellvorhersage (L5)
nav_order: 531
evidence_level: L5
indication_count: 3
drugbank_id: DB06654
monitor_inn: "Safinamide"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
last_modified_at: 2026-11-25
description: "Safinamidum: vorhergesagte neue Indikation Rasmussen-Enzephalitis (Rasmussen subacute encephalitis) (Evidenzstufe L5). Ursprüngliche Indikation: Malattia di Parkinson idiopatica"
---

# Safinamidum
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **3** 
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

## Safinamidum: Rasmussen-Enzephalitis (Rasmussen subacute encephalitis)
{: .text-alpha }

### Zusammenfassung

Safinamid (Handelsname Xadago) ist ein Arzneimittel; Zulassungen und deren Status in der Schweiz zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Für die Rasmussen-Enzephalitis (Rasmussen subacute encephalitis) liegt eine Vorhersage des Modells TxGNN vor. Dafür gibt es bisher weder klinische Studien noch Literatur. Die Evidenz beschränkt sich daher auf die reine Modellvorhersage.

<!-- review:begin ch-lic-20261201s-safinamidum-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Safinamid ist ein Arzneimittel, das in der Schweiz zugelassen und im Handel ist.“ Feste Angaben zu Zahl und Status der Zulassungen entfernt (Prüfung 2026-12-01), weil sie sich mit den wöchentlich aktualisierten Swissmedic-Daten ändern; die aktuelle Zahl und der Status stehen in der Kurzübersicht und in der Tabelle bei den Marktinformationen. Quelle: [Swissmedic – Zugelassene Packungen HAM / Zugelassene Arzneimittel HAM (Internetlisten)](https://www.swissmedic.ch/swissmedic/de/home/services/listen_neu.html).

<!-- review:end ch-lic-20261201s-safinamidum-1 -->

---

### Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Malattia di Parkinson idiopatica |
| Vorhergesagte neue Indikation | Rasmussen-Enzephalitis (Rasmussen subacute encephalitis) |
| TxGNN-Vorhersagewert | 0.9963 |
| Evidenzniveau | L5 |
| Marktstatus Schweiz | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Abwarten |

---

### Warum ist diese Vorhersage plausibel?

Safinamid hemmt reversibel das Enzym MAO-B. Zusätzlich blockiert es spannungsabhängige Natriumkanäle und beeinflusst die Freisetzung von Glutamat. Diese Eigenschaften könnten theoretisch für die Neuroentzündung und die Anfallsaktivität bei der Rasmussen-Enzephalitis von Bedeutung sein.

Die Erkrankung wird jedoch hauptsächlich durch eine T-Zell-vermittelte Autoimmunentzündung getrieben. Der mechanistische Zusammenhang ist deshalb spekulativ. Er stützt sich allein auf den hohen TxGNN-Vorhersagewert. Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Safinamidum (inoffizielle Übersetzung): „Der genaue Mechanismus, über den XADAGO seine therapeutische Wirkung bei PD ausübt, ist nicht bekannt. XADAGO ist ein Inhibitor der Monoaminoxidase B (MAO-B). Es wird angenommen, dass die Hemmung der MAO-B-Aktivität durch Blockade des Dopaminabbaus zu einem Anstieg der Dopaminspiegel und in der Folge zu einer Zunahme der dopaminergen Aktivität im Gehirn führt.“ Englischer Originalwortlaut: "The precise mechanism by which XADAGO exerts its therapeutic effects in PD is unknown. XADAGO is an inhibitor of monoamine oxidase B (MAO-B). Inhibition of MAO-B activity, by blocking the catabolism of dopamine, is thought to result in an increase in dopamine levels and a subsequent increase in dopaminergic activity in the brain." ([DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2), Fassung vom 2026-10-05; abgerufen am 2026-11-19).

---

### Marktinformationen Schweiz

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Kategorie (Heilmittelcode) | Anwendungsgebiet (Swissmedic) | Status |
|------|------|------|------|------|
| 65360 | Xadago 50 mg, compresse rivestite con film (+1 weitere Bezeichnung) | Synthetikum | Malattia di Parkinson idiopatica | Gültig |

Quelle: Swissmedic – Zugelassene Packungen und Zugelassene Arzneimittel (Humanarzneimittel); Produktname, Kategorie und Anwendungsgebiet im Wortlaut der Swissmedic-Listen. „Erloschen“: Gültigkeitsdauer der Zulassung abgelaufen oder in den aktuellen Swissmedic-Listen nicht mehr aufgeführt.

<!-- licenses:end -->

---

### Sicherheitshinweise

Bitte beachten Sie die Fachinformation für Sicherheitsinformationen.

---

### Fazit und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
- Die Vorhersage beruht ausschliesslich auf einem Modellwert. Es gibt keine klinischen Studien und keine Literatur, und der mechanistische Zusammenhang ist spekulativ, da die Erkrankung hauptsächlich autoimmun bedingt ist.

**Um fortzufahren, wird Folgendes benötigt:**
- Die Warnhinweise und Kontraindikationen aus der Swissmedic-Fachinformation (derzeit fehlend, blockiert die Sicherheitsprüfung)
- Angaben zum Wirkmechanismus aus DrugBank
- Präklinische Daten oder Fallberichte, die Safinamid direkt bei Rasmussen-Enzephalitis untersuchen
- Eine Prüfung der Verabreichungswege und der Ähnlichkeit zur ursprünglichen Indikation

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (Swissmedic-Liste der zugelassenen Packungen) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2) |
| 2026-12-01 | „zugelassen und im Handel“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [Swissmedic – Zugelassene Packungen HAM / Zugelassene Arzneimittel HAM (Internetlisten)](https://www.swissmedic.ch/swissmedic/de/home/services/listen_neu.html) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

