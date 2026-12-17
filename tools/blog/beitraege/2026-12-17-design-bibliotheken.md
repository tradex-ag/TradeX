---
slug: design-bibliotheken
title: Design-Bibliotheken: womit wir bei TradeX Oberflächen bauen
h1: Welche Design-Bibliotheken wir bei TradeX nutzen
description: Diese Design-Bibliotheken nutzen wir bei TradeX in ASEIO, ReachX, SupportX und auf der Website, und diese drei kommen neu dazu. Mit Lizenz und Zweck.
excerpt: Tailwind CSS, Geist und ein paar kleine Helfer tragen heute unsere Oberflächen. Neu dazu kommen EvilCharts, Transitions.dev und beUI. Was wofür ist und wie wir auswählen.
keyword: Design-Bibliotheken
category: So arbeiten wir
publishedAt: 2026-12-17
updatedAt: 2026-12-17
author: Lars Orlamünde
---

**Kurz gesagt:** Unsere Oberflächen bauen wir nicht von Null. Wir nutzen wenige, frei verfügbare Design-Bibliotheken und halten die Liste bewusst kurz. Heute sind das Tailwind CSS, shadcn/ui, Lucide-Icons, ein paar kleine Helfer und die Schriften Geist und JetBrains Mono. Dazu kommen Design-Skills, nach denen unsere KI-Modelle Oberflächen bauen. Neu ausgesucht haben wir EvilCharts für Diagramme, Transitions.dev für ruhige Übergänge und beUI für einzelne Bausteine. Hier steht, was wofür ist und wie wir auswählen.

## Warum wir Design-Bibliotheken nutzen

Unsere Software, allen voran ASEIO, zeigt Händlern viele Daten: Artikel, Preise, Aufträge, Gewinn je Artikel. Die Oberfläche soll ruhig und schnell lesbar sein. Jede Schaltfläche, jede Tabelle und jede Meldung selbst zu erfinden, kostet Zeit und führt zu einem Flickenteppich.

Design-Bibliotheken lösen das. Sie liefern geprüfte Bausteine, die überall gleich aussehen und sich gleich verhalten. Wir passen sie an unsere eigenen Design-Regeln an: wenige Farben, viel Weissraum, klare Schrift.

Drei Regeln gelten bei uns für jede Bibliothek:

- **Frei nutzbar.** Die Lizenz erlaubt den Einsatz in unserer Software, auch kommerziell.
- **Passt zu unserem Code.** ASEIO baut auf Next.js, React und Tailwind CSS. Eine Bibliothek muss sich dort einfügen. Bringt sie weitere Abhängigkeiten mit, muss sich das lohnen.
- **Ruhig statt verspielt.** Wer mit Preisen und Margen arbeitet, braucht Klarheit, keine Effekte.

## Schon im Einsatz

Diese Bibliotheken stecken heute fest in unseren Produkten: ASEIO (Marktplatz-Software), ReachX (Marketing), SupportX (Kundenservice) und diese Website. Die Liste stammt aus unserem Code, nicht aus dem Kopf. Aufgenommen ist nur, was im Code auch wirklich verwendet wird.

| Bibliothek | Wofür wir sie nutzen | Wo | Lizenz |
|---|---|---|---|
| [Tailwind CSS](https://tailwindcss.com/) | Gestaltung der Seiten | ASEIO, ReachX | MIT |
| [shadcn/ui](https://ui.shadcn.com/) | Grundbausteine wie Schaltfläche, Karte und Eingabefeld | ReachX | MIT |
| [Lucide](https://lucide.dev/) | Icons | ReachX | ISC |
| [next-themes](https://github.com/pacocoursey/next-themes) | Umschalten zwischen hellem und dunklem Modus | ReachX | MIT |
| [class-variance-authority](https://cva.style/) | Varianten von Bausteinen, zum Beispiel Schaltflächen in mehreren Grössen | ASEIO, ReachX | Apache 2.0 |
| [clsx](https://github.com/lukeed/clsx) | Klassen je nach Zustand zusammensetzen | ASEIO, ReachX | MIT |
| [tailwind-merge](https://github.com/dcastil/tailwind-merge) | Doppelte Tailwind-Klassen sauber auflösen | ASEIO, ReachX | MIT |
| [Geist](https://vercel.com/font) | Schrift für Text | alle | SIL Open Font License |
| [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | Schrift für Zahlen, Code und kleine Beschriftungen | ReachX, SupportX, Website | SIL Open Font License |
| [Fontsource](https://fontsource.org/) | Liefert Geist und JetBrains Mono als Paket aus | SupportX | MIT (Schriften OFL) |

### Tailwind CSS und shadcn/ui

Tailwind ist die Grundlage. Statt eigener CSS-Dateien beschreiben wir das Aussehen direkt am Baustein. Das hält Abstände, Farben und Grössen überall gleich. In ReachX kommen die Grundbausteine von shadcn/ui. Dort kopiert man den Code eines Bausteins ins eigene Projekt und passt ihn an, statt ein fertiges Paket einzubinden. Die Icons kommen von Lucide.

### Die kleinen Helfer

class-variance-authority, clsx und tailwind-merge arbeiten zusammen. Mit ihnen hat eine Schaltfläche feste Varianten, etwa „primär“ oder „klein“, und Klassen widersprechen sich nicht. Das klingt nach Kleinkram. Es verhindert aber, dass dieselbe Schaltfläche an zwei Stellen leicht anders aussieht.

### Geist und JetBrains Mono

Geist ist unsere Schrift für Text, in allen Produkten. JetBrains Mono setzen wir für Daten und kleine Beschriftungen ein, weil alle Zeichen gleich breit sind. In ASEIO übernimmt das Geist Mono. Besucher laden beide Schriften von unseren eigenen Servern, nicht von einem fremden Dienst.

## Design-Skills für unsere KI

Einen grossen Teil unseres Codes schreiben KI-Modelle. Damit sie Oberflächen in unserem Stil bauen, geben wir ihnen Design-Skills mit. Ein Skill ist eine Anleitung mit Regeln und Beispielen, die das Modell vor der Arbeit liest. tradex-design ist unser eigener Skill für alle Projekte. Die anderen liegen fest im ASEIO-Repository:

| Skill | Wofür | Lizenz |
|---|---|---|
| tradex-design | Unsere eigenen Design-Regeln für alle TradeX-Projekte: Farben, Schrift, Abstände, Formen, Bewegung, Komponenten, UX und Sprache | eigener Skill |
| [make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | Feinschliff: Radien, Schatten, Textumbruch, Zahlen, Hover und Klick | MIT |
| [transitions-dev und transitions-polish](https://github.com/Jakubantalik/transitions.dev) | Übergänge nach festen Regeln für Dauer und Bewegung | eigene Lizenz, freie Nutzung |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) (design-taste-frontend, redesign-existing-projects) | Hilft, Seiten zu bauen, die nicht nach Vorlage aussehen | MIT |

Der Skill transitions-dev stammt von Transitions.dev. Diese Bibliothek kennen wir also schon. Neu ist, ihre Übergänge auch gezielt in ASEIO einzubauen.

## Neu dazu

Diese drei Bibliotheken haben wir am 17. Dezember 2026 neu ausgesucht. In ASEIO eingebaut sind sie noch nicht. Zuerst prüfen wir, ob sie zu unserem Code und unseren Design-Regeln passen.

| Bibliothek | Wofür | Lizenz |
|---|---|---|
| [EvilCharts](https://evilcharts.com/) | Diagramme für Auswertungen und Gewinn-Karten | MIT |
| [Transitions.dev](https://transitions.dev/) | Ruhige Übergänge bei Fenstern und Meldungen | eigene Lizenz, freier Teil kostenlos, nicht als eigene Sammlung weitergeben |
| [beUI](https://beui.dev/) | Einzelne bewegte Bausteine, zum Beispiel Reiter und Menüs | MIT |

### EvilCharts für Auswertungen

EvilCharts ist eine Sammlung von Diagrammen, gebaut auf Recharts und shadcn/ui. Recharts wäre für ASEIO eine neue Abhängigkeit. Wir wollen damit Auswertungen und Gewinn-Karten in ASEIO zeigen, zum Beispiel wie sich der Gewinn je Artikel über die Monate entwickelt. Den Quellcode gibt es auf [GitHub](https://github.com/legions-developer/evilcharts).

### Transitions.dev für ruhige Übergänge

Transitions.dev liefert fertige Übergänge, vor allem als CSS, etwa wenn ein Fenster aufgeht oder eine Meldung erscheint. Die Übergänge berücksichtigen, wenn jemand im Betriebssystem weniger Bewegung eingestellt hat. Die freien Übergänge dürfen in eigenen Produkten genutzt werden, auch kommerziell. Für einen Teil gibt es ein Bezahl-Angebot. Wir nutzen nur den freien Teil. Den Quellcode gibt es auf [GitHub](https://github.com/Jakubantalik/transitions.dev).

### beUI für einzelne Bausteine

beUI ist eine Sammlung bewegter Bausteine für React, gebaut mit Tailwind CSS und Framer Motion. Framer Motion wäre für ASEIO neu. Wir nehmen daraus nur einzelne Teile, keine ganze Oberfläche. Auch hier gibt es ein Bezahl-Angebot mit fertigen Vorlagen. Wir nutzen nur die freien Bausteine. Den Quellcode gibt es auf [GitHub](https://github.com/starc007/ui-components).

## Was wir nicht genommen haben

Wir haben uns noch weitere Bibliotheken angesehen. Einige setzen stark auf Glas-Effekte und Animationen. Das ist gut gemacht, passt aber nicht zu einer Software, in der man Zahlen lesen will. Andere sind nur im Abo voll nutzbar. Beides hat mit der Qualität nichts zu tun, nur mit unserem Einsatzzweck.

## So bauen wir eine neue Bibliothek ein

Eine Bibliothek kommt bei uns nicht einfach ins Projekt. Der Weg ist immer gleich, so wie wir auch sonst arbeiten (mehr dazu in [Schneller programmieren heisst nicht schneller live](/blog/ki-produktivitaet-schneller-code/)):

1. **Erst prüfen, was schon da ist.** Gibt es im Code schon etwas, das die Aufgabe löst, nutzen wir das.
2. **Lizenz lesen.** Nicht die Zusammenfassung einer Liste, sondern die Lizenzdatei im Original.
3. **Kleiner Versuch an einer Stelle.** Ein Diagramm, ein Übergang, ein Baustein. Dann sehen wir, ob es zu unseren Design-Regeln passt und ob sich die zusätzlichen Abhängigkeiten lohnen.
4. **Prüfung durch ein zweites Modell und Freigabe durch einen Menschen.** Wie bei jeder anderen Änderung.

Jede neue Bibliothek bringt Code von aussen in die Software. Wie wir mit solchen Abhängigkeiten sicher umgehen, steht in unserer Wissensdatenbank [Sicherheit für Web-Apps](/wissen/sicherheit/), im Kapitel [Abhängigkeiten und Schwachstellen](/wissen/sicherheit/08-abhaengigkeiten-und-schwachstellen/).

## Was das für Online-Händler heisst

Auch ohne eigene Software gilt dasselbe Muster. Wer Werkzeuge für Shop, Marktplatz oder Auswertung auswählt, fährt mit wenigen, gut passenden Bausteinen besser als mit vielen. Prüfe vor dem Einsatz die Lizenz und ob das Werkzeug zu dem passt, was schon läuft. Eine ruhige, einheitliche Oberfläche spart jeden Tag Zeit beim Lesen.

## Häufige Fragen

### Was ist eine Design-Bibliothek?

Eine Sammlung fertiger Bausteine für Oberflächen: Schaltflächen, Tabellen, Diagramme, Übergänge oder Schriften. Man baut damit schneller und einheitlicher, statt jedes Teil selbst zu entwerfen.

### Kosten die Bibliotheken etwas?

Alle Bibliotheken in diesem Beitrag lassen sich kostenlos nutzen. Transitions.dev und beUI haben zusätzlich ein Bezahl-Angebot. Das brauchen wir nicht, wir nutzen nur die freien Teile.

### Warum so wenige Bibliotheken?

Jede Bibliothek muss gepflegt und aktuell gehalten werden. Wenige Bausteine heissen weniger Abhängigkeiten, weniger Konflikte und eine einheitlichere Oberfläche.

### Wann sind die neuen Bibliotheken in ASEIO zu sehen?

Erst nach der Prüfung. Zuerst testen wir sie an einzelnen Stellen. Wenn du wissen willst, wie ASEIO heute aussieht, [buch dir ein Erstgespräch](/termin/).
