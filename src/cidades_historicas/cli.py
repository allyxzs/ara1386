import argparse, json, sys
from .core import analyze, chart_svg, demo_city, demo_stops, story_for
from .server import serve

TITLES = {"en": "ARA 1386 — Historic City Guide (demo, 2026-12-17)",
          "pt": "ARA 1386 — Guia de Cidades Históricas (demo, 2026-12-17)",
          "es": "ARA 1386 — Guía de Ciudades Históricas (demo, 2026-12-17)"}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    if summary.get("city"):
        print(summary["city"])
    for p in summary["route"]:
        print(f"{p['position']}. {p['name']:<18} {p['type']:<8} {int(p['year'])}"
              f"  visit {float(p['visit_min']):>4.0f} min"
              f"  leg {p['leg_from_prev_m']:>6.0f} m")
        story = story_for(p, lang)
        if story:
            print(f"   {story}")
    print(f"{summary['count']} stops · {summary['span_years']} years "
          f"({summary['oldest_year']}–{summary['newest_year']}) · "
          f"walk {summary['total_walk_m']:.0f} m "
          f"({summary['total_walk_min']:.0f} min) · "
          f"visit {summary['total_visit_min']:.0f} min · "
          f"total {summary['total_min']:.0f} min · {summary['fit']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1386 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1386")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "roteiro", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--order", default="chrono",
                    choices=["chrono", "shortest"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_stops(), order=a.order, city=demo_city()), a.lang)
        return 0
    if a.cmd == "roteiro":
        if not a.arg:
            print("usage: ara1386 roteiro exemplo/cidade.json",
                  file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["stops"], order=data.get("order", a.order),
                     city=data.get("city", ""),
                     start=data.get("start")), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_stops()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
