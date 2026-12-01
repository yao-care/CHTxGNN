---
layout: default
title: Omeprazolum
parent: Nur Modellvorhersage (L5)
nav_order: 431
evidence_level: L5
indication_count: 1
drugbank_id: DB00338
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-25
description: "Omeprazolum: vorhergesagte neue Indikation Duodenalobstruktion (duodenal obstruction) (Evidenzstufe L5). Ursprüngliche Indikation: Ulcustherapie, Zollinger-Ellison-Syndrom"
---

# Omeprazolum
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **1** 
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

## Omeprazolum: Duodenalobstruktion (duodenal obstruction)
{: .text-alpha }

---

### Zusammenfassung

Omeprazol ist ein Säureblocker (Protonenpumpenhemmer). Das Modell sagt voraus, dass er bei einer Duodenalobstruktion (duodenal obstruction) nützlich sein könnte, vermutlich indirekt über die Behandlung zugrunde liegender Zwölffingerdarmgeschwüre. Die Evidenz ist gering: Es gibt keine Studie, die diese Erkrankung direkt untersucht, sodass die Vorhersage allein auf dem Modell beruht (Evidenzniveau L5).

<!-- review:begin ch-lic-20261201s-omeprazolum-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Omeprazol ist ein Säureblocker (Protonenpumpenhemmer), der in der Schweiz im Handel ist.“ Feste Angaben zu Zahl und Status der Zulassungen entfernt (Prüfung 2026-12-01), weil sie sich mit den wöchentlich aktualisierten Swissmedic-Daten ändern; die aktuelle Zahl und der Status stehen in der Kurzübersicht und in der Tabelle bei den Marktinformationen. Quelle: [Swissmedic – Zugelassene Packungen HAM / Zugelassene Arzneimittel HAM (Internetlisten)](https://www.swissmedic.ch/swissmedic/de/home/services/listen_neu.html).

<!-- review:end ch-lic-20261201s-omeprazolum-1 -->

---

### Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Ulcustherapie, Zollinger-Ellison-Syndrom |
| Vorhergesagte neue Indikation | Duodenalobstruktion (duodenal obstruction) |
| TxGNN-Vorhersagewert | 0.9964 |
| Evidenzniveau | L5 |
| Marktstatus Schweiz | Im Handel (gültige Zulassungen: mindestens 1) |
| Anzahl Zulassungen | mindestens 1 |
| Empfohlene Entscheidung | Abwarten |

---

### Warum ist diese Vorhersage plausibel?

Omeprazol hemmt die Protonenpumpe der Magenschleimhaut und senkt dadurch die Säureproduktion. Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Omeprazolum (inoffizielle Übersetzung): „Omeprazol gehört zu einer Klasse antisekretorischer Verbindungen, den substituierten Benzimidazolen, die die Magensäuresekretion durch spezifische Hemmung des H + /K + -ATPase-Enzymsystems an der sekretorischen Oberfläche der Belegzelle des Magens unterdrücken. Da dieses Enzymsystem als die Säure-(Protonen-)Pumpe in der Magenschleimhaut gilt, wurde Omeprazol als Magensäurepumpenhemmer charakterisiert, da es den letzten Schritt der Säureproduktion blockiert.“ Englischer Originalwortlaut: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), Fassung vom 2024-03-19; abgerufen am 2026-11-19).

Eine Verengung oder Verlegung des Zwölffingerdarms entsteht häufig als Folge eines Geschwürs. Eine Säurehemmung könnte das Geschwür zur Abheilung bringen und die entzündliche Schwellung verringern, die zur Einengung beiträgt.

Dieser Effekt wäre nur indirekt. Eine feste, narbige oder mechanische Verengung kann Omeprazol nicht beseitigen; hier sind in der Regel endoskopische Aufdehnung oder eine Operation nötig. Der hohe Vorhersagewert ist eine Modellrechnung und ersetzt keine klinischen Belege.

---

### Klinische Studien

| Studiennummer | Phase | Status | Teilnehmer | Wichtige Ergebnisse |
|---------|------|------|------|---------|
| [NCT00557921](https://clinicaltrials.gov/study/NCT00557921) | Phase 3 | Abgebrochen | 5000 | Prüfte die Kombination Clopidogrel plus Omeprazol gegenüber Clopidogrel allein zur Senkung von Blutungen im oberen Magen-Darm-Trakt und symptomatischen Geschwüren bei gleichzeitiger Aspirintherapie. Duodenalobstruktion war nicht Gegenstand der Studie; der Abbruch schränkt die Aussagekraft zusätzlich ein. |

---

### Literaturbelege

| PMID | Jahr | Typ | Zeitschrift | Wichtige Ergebnisse |
|------|-----|------|------|---------|
| [7795284](https://pubmed.ncbi.nlm.nih.gov/7795284/) | 1995 | Kohorte/Fallbeschreibung | The Italian Journal of Gastroenterology | Jugendlicher mit Zwölffingerdarmgeschwür und Engstelle am Bulbus. Vier Monate Omeprazol veränderten den endoskopischen Befund nicht; erst die Behandlung der Helicobacter-pylori-Infektion heilte Geschwür und Engstelle. |
| [9005711](https://pubmed.ncbi.nlm.nih.gov/9005711/) | 1996 | Übersicht/Fallbericht | Acta Medica Portuguesa | Morbus Crohn mit Magen-Zwölffingerdarm-Beteiligung und Magenausgangsverengung. Prednisolon und Omeprazol halfen nicht, eine Operation war nötig. |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Fallbericht | Surgery Today | Morbus Crohn des Zwölffingerdarms mit anhaltender Magenausgangsverengung, operativ behandelt. |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Fallbericht | Surgical Endoscopy | Riesiges Anastomosengeschwür nach Magenoperation; mögliche Komplikationen sind unter anderem Obstruktion und Perforation. |
| [1475769](https://pubmed.ncbi.nlm.nih.gov/1475769/) | 1992 | Übersicht | Therapeutische Umschau | Diagnostik der Ulkuskrankheit; erwähnt bildgebende Abklärung bei Magenausgangsverengung. |

Die Publikationen sind Einzelfälle oder Übersichten und belegen keinen Nutzen von Omeprazol bei Duodenalobstruktion. Zwei Fälle zeigen im Gegenteil, dass Omeprazol allein die Verengung nicht behob.

---

### Marktinformationen Schweiz

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Kategorie (Heilmittelcode) | Anwendungsgebiet (Swissmedic) | Status |
|------|------|------|------|------|
| 60486 | Omeprazol MUT Sandoz 10 mg, Filmtabletten (+2 weitere Bezeichnungen) | Synthetikum | Ulcustherapie, Zollinger-Ellison-Syndrom | Gültig |

Die ausgewerteten Daten enthalten nur einen Teil der Packungen dieses Wirkstoffs; die Liste kann unvollständig sein.

Quelle: Swissmedic – Zugelassene Packungen und Zugelassene Arzneimittel (Humanarzneimittel); Produktname, Kategorie und Anwendungsgebiet im Wortlaut der Swissmedic-Listen. „Erloschen“: Gültigkeitsdauer der Zulassung abgelaufen oder in den aktuellen Swissmedic-Listen nicht mehr aufgeführt.

<!-- licenses:end -->

---

### Sicherheitshinweise

Bitte beachten Sie die Fachinformation für Sicherheitsinformationen.

---

### Fazit und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
- Keine Studie untersucht die Duodenalobstruktion direkt, und die vorliegenden Fallberichte zeigen eher, dass Omeprazol eine feste Verengung nicht löst. Der hohe Modellwert allein genügt nicht.

**Um fortzufahren, wird Folgendes benötigt:**
- Kontrollierte klinische Daten zu Omeprazol bei Duodenalobstruktion, etwa bei Verengungen durch Ulkus-Entzündung
- Angaben zum Wirkmechanismus aus einer verlässlichen Arzneimittelquelle
- Auswertung der Fachinformation (Warnhinweise, Kontraindikationen) von Swissmedic, bevor eine Sicherheitsbeurteilung möglich ist

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (Swissmedic-Liste der zugelassenen Packungen) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-01 | „im Handel“ → entfernt | Korrigiert | [Swissmedic – Zugelassene Packungen HAM / Zugelassene Arzneimittel HAM (Internetlisten)](https://www.swissmedic.ch/swissmedic/de/home/services/listen_neu.html) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

