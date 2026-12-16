from documenteer.conf.guide import *  # noqa: F401 F403

exclude_patterns.extend(  # noqa: F405
    [
        "_static/*.txt",
    ]
)

# Link to the DP0.2 and DP0.3 documentation sites from the navigation bar,
# after this site's own sections and before the "Rubin docs" link that
# Documenteer adds.
html_theme_options["external_links"][0:0] = [  # noqa: F405
    {"name": "DP0.2", "url": "https://dp0-2.lsst.io"},
    {"name": "DP0.3", "url": "https://dp0-3.lsst.io"},
]
