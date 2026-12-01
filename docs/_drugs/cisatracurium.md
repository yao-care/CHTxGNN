---
layout: default
title: Cisatracurium
parent: Nur Modellvorhersage (L5)
nav_order: 34
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Cisatracurium: vorhergesagte neue Indikation Cauda-equina-Syndrom (Evidenzstufe L5). Ursprüngliche Indikation: Muskelrelaxans"
monitor_inn: "CISATRACURIUM"
predicted_indications: ["cauda equina syndrome", "preeclampsia", "obsolete neurogenic bladder (disease)", "migraine disorder", "thrombotic disease", "irritable bowel syndrome", "migraine with brainstem aura", "mild pre-eclampsia", "severe pre-eclampsia", "neurocirculatory asthenia"]
---

# Cisatracurium
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **10** 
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

## Cisatracurium: Von Muskelrelaxans zu Cauda-equina-Syndrom
{: .text-alpha }

## Zusammenfassung

Cisatracurium wird in der Schweiz als Muskelrelaxans eingesetzt, vor allem in der Anästhesie und auf der Intensivstation. Die Modellvorhersage nennt als mögliche neue Indikation das Cauda-equina-Syndrom, doch dafür gibt es weder klinische Studien noch Literatur und keinen erkennbaren Wirkmechanismus. Die Vorhersage beruht allein auf einem Modellwert (Evidenzniveau L5) und ist derzeit nicht belastbar.

---

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Muskelrelaxans |
| Vorhergesagte neue Indikation | Cauda-equina-Syndrom |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzniveau | L5 (nur Modellvorhersage) |
| Marktstatus Schweiz | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Abwarten |

---

## Warum ist diese Vorhersage plausibel?

Die Vorhersage ist aus heutiger Sicht **kaum plausibel**. Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Cisatracurium (inoffizielle Übersetzung): „Cisatracuriumbesilat bindet kompetitiv an cholinerge Rezeptoren der motorischen Endplatte und antagonisiert die Wirkung von Acetylcholin, was zu einer Blockade der neuromuskulären Übertragung führt. Diese Wirkung wird durch Acetylcholinesterase-Hemmer wie Neostigmin antagonisiert.“ Englischer Originalwortlaut: "Cisatracurium besylate binds competitively to cholinergic receptors on the motor end-plate to antagonize the action of acetylcholine, resulting in blockade of neuromuscular transmission. This action is antagonized by acetylcholinesterase inhibitors such as neostigmine." ([DailyMed: cisatracurium besylate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67908e20-044d-454d-9c51-bf106e817bd0), Fassung vom 2026-10-14; abgerufen am 2026-11-19). Bekannt ist, dass Cisatracurium als nicht depolarisierendes Muskelrelaxans an nikotinischen Acetylcholinrezeptoren der neuromuskulären Endplatte wirkt.

Das Cauda-equina-Syndrom ist ein neurologischer Notfall, der durch eine Kompression der Nervenwurzeln entsteht und chirurgisch durch Dekompression behandelt wird. Eine neuromuskuläre Blockade greift an dieser Ursache nicht an. Der sehr hohe Modellwert stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat. Er ist kein biologischer Beleg und stützt sich auf keine klinischen oder publizierten Befunde.

Auch die weiteren vom Modell vorhergesagten Indikationen (u. a. Präeklampsie, neurogene Blase, Migräne, thrombotische Erkrankung, Reizdarmsyndrom) haben keinen therapeutischen Mechanismus. Die wenigen gefundenen Publikationen betreffen die Anwendung von Cisatracurium als Muskelrelaxans in der Anästhesie (z. B. Kaiserschnitt, Lebertransplantation), nicht die Behandlung dieser Erkrankungen.

---

## Klinische Studien

Derzeit keine verwandten klinischen Studien registriert

---

## Literaturbelege

Derzeit keine verwandte Literatur verfügbar

---

## Marktinformationen Schweiz

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Kategorie (Heilmittelcode) | Anwendungsgebiet (Swissmedic) | Status |
|------|------|------|------|------|
| 53677 | Nimbex 5mg/2.5ml, Injektionslösung (+1 weitere Bezeichnung) | Synthetikum | Muskelrelaxans | Gültig |

Quelle: Swissmedic – Zugelassene Packungen und Zugelassene Arzneimittel (Humanarzneimittel); Produktname, Kategorie und Anwendungsgebiet im Wortlaut der Swissmedic-Listen. „Erloschen“: Gültigkeitsdauer der Zulassung abgelaufen oder in den aktuellen Swissmedic-Listen nicht mehr aufgeführt.

<!-- licenses:end -->

---

## Sicherheitshinweise

- **Arzneimittelwechselwirkungen**: Insgesamt wurden 61 Wechselwirkungen erfasst. Die wichtigsten:
  - **Schwerwiegend (Major)**: Kanamycin, Neomycin, Paromomycin, Polymyxin B, Streptomycin. Diese Antibiotika können die neuromuskuläre Blockade verstärken.
  - **Mittelschwer (Moderate)**: Amphotericin B (mehrere Formulierungen), Doxycyclin, Tetracyclin, Minocyclin, Magnesiumchlorid, Magnesiumsulfat, Mannitol, Metoclopramid, Vancomycin, topisches Neomycin.
  - **Gering (Minor)**: Ranitidin, Ranitidin (Bismutcitrat).
  - Magnesiumsulfat ist besonders relevant bei Schwangeren mit Präeklampsie, da es die neuromuskuläre Blockade verstärkt.

Angaben zu Warnhinweisen und Kontraindikationen aus der Fachinformation liegen nicht vor. Bitte beachten Sie die Fachinformation für Sicherheitsinformationen.

---

## Fazit und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
- Es gibt keine klinischen Studien oder Literatur zur vorhergesagten Indikation und keinen plausiblen Wirkmechanismus. Der hohe Modellwert allein genügt nicht.
- Auch die übrigen vorhergesagten Indikationen zeigen keinen therapeutischen Nutzen, sondern höchstens die Anwendung des Arzneimittels als Muskelrelaxans bei betroffenen Patientinnen und Patienten.

**Um fortzufahren, wird Folgendes benötigt:**
- Auswertung der Fachinformation von Swissmedic (Warnhinweise und Kontraindikationen), da die Sicherheitsprüfung sonst nicht möglich ist
- Ergänzung des Wirkmechanismus aus DrugBank
- Präklinische oder klinische Belege, die einen therapeutischen Nutzen bei einer der vorhergesagten Erkrankungen plausibel machen
- Klärung, ob eine intravenöse Anwendung bei der vorhergesagten Erkrankung überhaupt sinnvoll wäre

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: cisatracurium besylate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67908e20-044d-454d-9c51-bf106e817bd0) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

