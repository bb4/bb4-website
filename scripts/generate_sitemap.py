#!/usr/bin/env python3
"""Write sitemap.xml with substantive indexable URLs only."""

from __future__ import annotations

import sys
from pathlib import Path

SITE_ORIGIN = "https://barrybecker4.org"

# (path, changefreq, priority) — paths are site URLs without origin.
# Directory indexes use trailing slash.
ENTRIES: list[tuple[str, str, str]] = [
    ("/", "monthly", "1.0"),
    ("/about.html", "yearly", "0.6"),
    ("/privacy-policy.html", "yearly", "0.5"),
    # Personal
    ("/personal/life-journal/", "yearly", "0.8"),
    ("/personal/life-journal/early-years.html", "yearly", "0.6"),
    ("/personal/life-journal/high-school.html", "yearly", "0.6"),
    ("/personal/life-journal/college.html", "yearly", "0.6"),
    ("/personal/life-journal/graduate-school.html", "yearly", "0.6"),
    ("/personal/life-journal/adulthood.html", "yearly", "0.6"),
    ("/personal/life-journal/career.html", "yearly", "0.6"),
    ("/personal/life-journal/raising-brian.html", "yearly", "0.6"),
    ("/personal/life-journal/retirement.html", "yearly", "0.6"),
    ("/personal/near_death_exps.html", "yearly", "0.5"),
    ("/personal/photos.html", "yearly", "0.4"),
    ("/personal/shannas_pearls.html", "yearly", "0.4"),
    ("/personal/favorites/favorite-books.html", "yearly", "0.5"),
    ("/personal/favorites/favorite-movies.html", "yearly", "0.5"),
    ("/personal/favorites/favorite-recipes.html", "yearly", "0.5"),
    # Interests
    ("/interests/go/go-lessons.html", "yearly", "0.8"),
    ("/interests/go/go_terminology.html", "yearly", "0.6"),
    ("/interests/go/go_club_calendar.html", "yearly", "0.4"),
    ("/interests/puzzles/puzzles.html", "yearly", "0.7"),
    ("/interests/puzzles/puzzle_answers.html", "yearly", "0.5"),
    ("/interests/aikido/aikido_index.html", "yearly", "0.6"),
    ("/interests/aikido/aikido_grammar.html", "yearly", "0.5"),
    ("/interests/aikido/all_techniques.html", "yearly", "0.5"),
    ("/interests/aikido/all_unique.html", "yearly", "0.5"),
    ("/interests/aikido/technique_builder.html", "yearly", "0.5"),
    ("/interests/aikido/technique_builder_desc.html", "yearly", "0.4"),
    ("/interests/aikido/testing_thoughts.html", "yearly", "0.4"),
    ("/interests/bitcoin.html", "yearly", "0.5"),
    ("/interests/computer_power.html", "yearly", "0.5"),
    # Professional
    ("/professional/patents.html", "yearly", "0.7"),
    ("/professional/resume/resume.html", "yearly", "0.8"),
    ("/professional/journal_papers.html", "yearly", "0.6"),
    ("/professional/psycho_profile.html", "yearly", "0.4"),
    # Games / projects
    ("/multiplayer-games/", "monthly", "0.8"),
    ("/multiplayer-games/games/depths-and-dragons.html", "monthly", "0.7"),
    ("/multiplayer-games/games/fermi-showdown.html", "monthly", "0.7"),
    ("/multiplayer-games/games/warfront.html", "monthly", "0.7"),
    ("/multiplayer-games/games/tank-battle.html", "monthly", "0.6"),
    ("/multiplayer-games/games/matchwise.html", "monthly", "0.6"),
    ("/multiplayer-games/games/galactic-conflict.html", "monthly", "0.6"),
    ("/multiplayer-games/games/world-conflict.html", "monthly", "0.6"),
    ("/multiplayer-games/games/into-the-singularity.html", "monthly", "0.6"),
    ("/multiplayer-games/games/galactopoly.html", "monthly", "0.6"),
    ("/multiplayer-games/games/quantum-tic-tac-toe.html", "monthly", "0.6"),
    ("/multiplayer-games/games/capablanca-shogi-chess.html", "monthly", "0.6"),
    ("/multiplayer-games/games/babble.html", "monthly", "0.6"),
    ("/multiplayer-games/games/word-shake.html", "monthly", "0.6"),
    ("/multiplayer-games/games/sudoku-race.html", "monthly", "0.6"),
    ("/multiplayer-games/games/space-war.html", "monthly", "0.6"),
    ("/multiplayer-games/games/snake.html", "monthly", "0.6"),
    ("/multiplayer-games/games/barricade.html", "monthly", "0.6"),
    ("/multiplayer-games/games/web-hockey.html", "monthly", "0.6"),
    ("/multiplayer-games/games/splash.html", "monthly", "0.6"),
    ("/multiplayer-games/games/code-cracker.html", "monthly", "0.6"),
    ("/multiplayer-games/games/mastery-quest.html", "monthly", "0.6"),
    ("/multiplayer-games/games/q-day.html", "monthly", "0.6"),
    ("/multiplayer-games/games/ethics-check.html", "monthly", "0.6"),
    ("/bb4-projects/bb4-games/games_index.html", "yearly", "0.7"),
    ("/bb4-projects/bb4-puzzles/puzzles_index.html", "yearly", "0.7"),
    ("/bb4-projects/bb4-simulations/simulations_index.html", "yearly", "0.7"),
    ("/bb4-projects/bb4-adventure/adventure_index.html", "yearly", "0.5"),
    ("/bb4-projects/bb4-common/run-instructions.html", "yearly", "0.4"),
    ("/programming-projects/zen_garden/zen_garden.html", "yearly", "0.5"),
    ("/programming-projects/bayes-rule-viz/", "yearly", "0.6"),
    ("/programming-projects/btc-price-model/", "yearly", "0.6"),
    ("/programming-projects/go-score-estimator/", "yearly", "0.6"),
    ("/programming-projects/wealth-concentration-model/", "yearly", "0.6"),
    ("/programming-projects/economy-simulation/", "yearly", "0.6"),
    ("/programming-projects/economy-simulation/economy-analysis1.html", "yearly", "0.5"),
    ("/programming-projects/economy-simulation/economy-analysis2.html", "yearly", "0.5"),
    (
        "/programming-projects/economy-simulation/economic-analysis-inequality.html",
        "yearly",
        "0.5",
    ),
    (
        "/programming-projects/economy-simulation/economic-analysis-plenty-unevenly.html",
        "yearly",
        "0.5",
    ),
    (
        "/programming-projects/economy-simulation/economy-analysis-AI-after-paycheck.html",
        "yearly",
        "0.5",
    ),
    (
        "/programming-projects/economy-simulation/economy-analysis-AI-btc.html",
        "yearly",
        "0.5",
    ),
    ("/programming-projects/Johns-game/", "yearly", "0.4"),
    ("/programming-projects/threejs-graph-demo/graph-demo.html", "yearly", "0.4"),
    # Movies
    ("/movies/alien/props.html", "yearly", "0.4"),
    # School / math league (landing + substantive pages; not quizzes/tests)
    ("/school/math/pioneerMathLeague/", "yearly", "0.6"),
    ("/school/math/pioneerMathLeague/mathLeaguePlan.html", "yearly", "0.5"),
    ("/school/math/pioneerMathLeague/testTakingHints.html", "yearly", "0.5"),
    ("/school/math/pioneerMathLeague/sampleProblems.html", "yearly", "0.5"),
    ("/school/math/pioneerMathLeague/bonusProblems.html", "yearly", "0.5"),
    ("/school/math/pioneerMathLeague/bonusProblemSolutions.html", "yearly", "0.4"),
    ("/school/math/pioneerMathLeague/probabilityLecture.html", "yearly", "0.5"),
    ("/school/math/pioneerMathLeague/glassTokenGameRules.html", "yearly", "0.4"),
    ("/school/math/pioneerMathLeague/relevantQuotes.html", "yearly", "0.4"),
    ("/school/math/pioneerMathLeague/summerMathLeagueVision.html", "yearly", "0.4"),
    ("/school/math/amsMathLeague/", "yearly", "0.5"),
    ("/school/logan/logan_AP_analysis_2010-14.html", "yearly", "0.4"),
    ("/school/mathSheet/mathSheet.html", "yearly", "0.4"),
    ("/school/scratch_intro.html", "yearly", "0.3"),
    ("/school/csc/career-day.html", "yearly", "0.3"),
]


def render_url(path: str, changefreq: str, priority: str) -> str:
    loc = f"{SITE_ORIGIN}{path}" if path != "/" else f"{SITE_ORIGIN}/"
    return (
        "  <url>\n"
        f"    <loc>{loc}</loc>\n"
        f"    <changefreq>{changefreq}</changefreq>\n"
        f"    <priority>{priority}</priority>\n"
        "  </url>\n"
    )


def main() -> int:
    out = Path(
        sys.argv[1]
        if len(sys.argv) > 1
        else "source/html/barrybecker4/sitemap.xml"
    )
    body = "".join(render_url(path, freq, pri) for path, freq, pri in ENTRIES)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}"
        "</urlset>\n"
    )
    out.write_text(xml, encoding="utf-8")
    print(f"Wrote {len(ENTRIES)} URLs to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
