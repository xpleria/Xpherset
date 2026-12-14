PATCHES = {
    'reading-sources-for-model-docs/SKILL.md': [
        ('RE', r'Use when a design doc needs values with a reading status[^\n]*', 'Use when model inputs need evidence labels for read, snippet, or synthetic values.', 1),
        (' or the `pdf` skill renderer', ' or another PDF renderer'),
        ('distinguish profile selection from species suitability: a profile threshold is not evidence that each species has that tolerance', 'distinguish the quantities and contexts a field describes'),
        ('then run `pdftotext -layout -enc UTF-8 <scratch>/source.pdf <scratch>/source.txt` to locate the exact entry and printed page', 'then use Poppler’s `pdftotext` if installed, or an available PDF reader or renderer, to locate the exact entry and printed page'),
        ('For plotted values, render the relevant page', 'For plotted values, if a PDF renderer is available, render the relevant page'),
        ('Two-column papers: use `pdftotext -raw`, not `-layout`; `-layout` interleaves columns and scrambles table rows. For tables, compare both and trust only rows whose name and values sit on one line.', 'For columns start with default reading order; try layout mode for tables, and verify uncertain rows on the rendered page.'),
        ('render source.pdf --pages N', 'render <scratch>/source.pdf --pages N'),
        ('(no `python -c`, no heredocs)', '(using the active runtime’s approved invocation)'),
        ('RE', r'- Publisher PDFs \([^\n]*', '- Publisher PDFs often answer 403. Look for author-hosted or institutional copies via `web_search`, open repositories and, for biomedical articles, the open full-text XML of the Europe PMC service.', 1),
        ('Keep vertical water depth, horizontal offset from a named shoreline, and vegetation-band width in separate fields; likewise distinguish water chemistry from substrate chemistry.', 'Keep distinct measurements separate, such as room-air and surface-temperature readings.'),
        ('RE', r'- Where the project uses compact labels[^\n]*', '- Apply the project’s documented provenance labels or define a short legend distinguishing direct, derived, second-hand, and synthetic evidence. Count markers by script if reporting totals.', 1),
    ],
}
