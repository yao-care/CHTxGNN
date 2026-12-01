---
layout: default
title: Pibrentasvir
parent: Nur Modellvorhersage (L5)
nav_order: 74
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Pibrentasvir: vorhergesagte neue Indikation Hepatitis-B-Virusinfektion (Evidenzstufe L5). Ursprüngliche Indikation: Chronische Hepatitis C"
monitor_inn: "pibrentasvir"
predicted_indications: ["hepatitis B virus infection", "HIV infectious disease", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Pibrentasvir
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

## Pibrentasvir: Von chronischer Hepatitis C zu Hepatitis-B-Virusinfektion
{: .text-alpha }

---

## Zusammenfassung

Die Schweizer Zulassungen von Pibrentasvir als Maviret Filmtabletten zur Behandlung der chronischen Hepatitis C und deren Status zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Das Modell TxGNN sagt eine mögliche Wirksamkeit bei einer Hepatitis-B-Virusinfektion voraus, doch gibt es dafür weder klinische Studien noch passende Literatur. Die Vorhersage beruht allein auf dem Modell (Evidenzniveau L5) und hat keinen erkennbaren pharmakologischen Hintergrund.

<!-- review:begin ch-lic-20261201e-pibrentasvir-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Pibrentasvir ist in der Schweiz als Maviret Filmtabletten zur Behandlung der chronischen Hepatitis C zugelassen.“ Feste Angabe, dass das Arzneimittel in der Schweiz zugelassen bzw. im Handel ist, entfernt (Prüfung 2026-12-01), weil sich der Zulassungsstatus mit den wöchentlich aktualisierten Swissmedic-Daten ändern kann; Zahl und Status der Zulassungen stehen in der Kurzübersicht und in der Tabelle bei den Marktinformationen. Die übrigen Angaben des Satzes bleiben unverändert. Quelle: [Swissmedic – Zugelassene Arzneimittel HAM / Zugelassene Packungen HAM (Verzeichnisse Humanarzneimittel)](https://www.swissmedic.ch/de/therapeutic-products-lists-data/listen-und-verzeichnisse/verzeichnisse-humanarzneimittel.html).

<!-- review:end ch-lic-20261201e-pibrentasvir-1 -->

---

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Chronische Hepatitis C |
| Vorhergesagte neue Indikation | Hepatitis-B-Virusinfektion |
| TxGNN-Vorhersagewert | 0,9980 |
| Evidenzniveau | L5 (nur Modellvorhersage) |
| Marktstatus Schweiz | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Abwarten |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Pibrentasvir folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Inhibitor des Nichtstrukturproteins 5A“. Englischer Originalwortlaut: "Nonstructural protein 5A inhibitor" ([ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist aus den Daten, dass Pibrentasvir das HCV-Protein NS5A hemmt. Es wird gemeinsam mit Glecaprevir eingesetzt, einem NS3/4A-Proteasehemmer.

Zwischen Hepatitis C und Hepatitis B besteht vor allem eine klinische Nähe: Beide Infektionen betreffen die Leber und führen zu chronischer Lebererkrankung. Ein gemeinsamer Wirkmechanismus ist jedoch nicht erkennbar. Das Hepatitis-B-Virus ist ein DNA-Virus, das sich über reverse Transkription vermehrt, und es besitzt kein Gegenstück zu NS5A. Der hohe Vorhersagewert stammt vom TxGNN-Modell (Deep Learning) und spiegelt wahrscheinlich Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, und keine tatsächliche pharmakologische Verbindung oder biologische Evidenz.

Die gefundene Literatur behandelt ausschliesslich die Hepatitis-C-Therapie. Hepatitis B wird dort nur am Rande im Rahmen allgemeiner Übersichten zu viralen Hepatitiden erwähnt.

---

## Klinische Studien

Derzeit keine verwandten klinischen Studien registriert

---

## Literaturbelege

Die folgenden Arbeiten stammen aus der Recherche zu dieser Indikation. Keine davon untersucht Pibrentasvir bei Hepatitis B.

| PMID | Jahr | Typ | Zeitschrift | Wichtige Ergebnisse |
|------|-----|------|------|---------|
| [31981264](https://pubmed.ncbi.nlm.nih.gov/31981264/) | 2020 | Kohortenstudie | Journal of Viral Hepatitis | Retrospektive Daten von 108 Patienten mit Hepatitis C und schwerer Niereninsuffizienz (CKD-Stadium 4 oder 5) in Taiwan unter Glecaprevir/Pibrentasvir über 8–12 Wochen; betrifft Hepatitis C, nicht B. |
| [30982721](https://pubmed.ncbi.nlm.nih.gov/30982721/) | 2019 | Übersichtsarbeit | The Lancet Gastroenterology & Hepatology | Überblick zur Hepatitis-C-Infektion bei Kindern und Jugendlichen; kurze, orale, kurative Therapien mit direkt wirkenden Virostatika haben die Behandlung verändert. |
| [34092970](https://pubmed.ncbi.nlm.nih.gov/34092970/) | 2021 | Übersichtsarbeit | World Journal of Gastroenterology | Behandlung viraler Hepatitiden bei Kindern; bei HBV ist die Therapie weiterhin nicht kurativ, bei HCV sind direkt wirkende Virostatika verfügbar. |
| [35579223](https://pubmed.ncbi.nlm.nih.gov/35579223/) | 2022 | Übersichtsarbeit | European Journal of General Practice | Diagnose und Behandlung der chronischen Hepatitis C in der Hausarztpraxis. |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Übersichtsarbeit | Seminars in Liver Disease | Wiederbehandlung von Hepatitis-C-Patienten nach Versagen direkt wirkender Virostatika. |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Konferenzbericht | AIDS Reviews | Bericht der Internationalen Konferenz zu viraler Hepatitis 2017; Schwerpunkt auf pangenotypischen HCV-Therapien. |
| [42127258](https://pubmed.ncbi.nlm.nih.gov/42127258/) | 2026 | Konferenzbericht | Topics in Antiviral Medicine | Zusammenfassung der CROI 2026 zu Epidemiologie und Behandlung viraler Hepatitiden; keine Daten zu Pibrentasvir. |

---

## Marktinformationen Schweiz

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Kategorie (Heilmittelcode) | Anwendungsgebiet (Swissmedic) | Status |
|------|------|------|------|------|
| 66472 | Maviret Filmtabletten | Synthetikum | Chronische Hepatitis C | Gültig |

Quelle: Swissmedic – Zugelassene Packungen und Zugelassene Arzneimittel (Humanarzneimittel); Produktname, Kategorie und Anwendungsgebiet im Wortlaut der Swissmedic-Listen. „Erloschen“: Gültigkeitsdauer der Zulassung abgelaufen oder in den aktuellen Swissmedic-Listen nicht mehr aufgeführt.

<!-- licenses:end -->

---

## Fazit und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
- Es gibt keine klinischen Studien und keine Literatur, die Pibrentasvir bei Hepatitis B untersuchen. Auch ein plausibler Wirkmechanismus fehlt, da NS5A ein HCV-spezifisches Ziel ist.
- Der hohe TxGNN-Wert stammt vom TxGNN-Modell (Deep Learning) und spiegelt vermutlich Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, und keine tatsächliche pharmakologische Verbindung oder biologische Evidenz.

**Um fortzufahren, wird Folgendes benötigt:**
- Präklinische Daten (z. B. Zellkultur), die eine antivirale Aktivität gegen HBV zeigen
- Der Wirkmechanismus von Pibrentasvir aus einer verlässlichen Quelle
- Die Fachinformation von Swissmedic mit Warnhinweisen und Kontraindikationen, da Sicherheitsdaten derzeit fehlen und eine Sicherheitsprüfung noch nicht möglich ist
- Ein Vergleich mit den weiteren vorhergesagten Indikationen, darunter HIV-Infektion; dort betreffen die Daten die Behandlung der Hepatitis C bei HIV-Koinfektion und keine Wirkung auf HIV selbst

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (Swissmedic-Liste der zugelassenen Packungen) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL3545123 (pibrentasvir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545123) |
| 2026-12-01 | „in der Schweiz zugelassen／im Handel“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [Swissmedic – Zugelassene Arzneimittel HAM / Zugelassene Packungen HAM (Verzeichnisse Humanarzneimittel)](https://www.swissmedic.ch/de/therapeutic-products-lists-data/listen-und-verzeichnisse/verzeichnisse-humanarzneimittel.html) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

