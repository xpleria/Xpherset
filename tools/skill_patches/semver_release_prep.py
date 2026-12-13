PATCHES = {
    'semver-release-prep/SKILL.md': [
        ('The crew Orchestrator tags and pushes; the task is the prepared branch only.', 'The release owner handles tagging and pushing; prepare the branch only.'),
        ('repo AGENTS.md, crew page and git/commit doc', 'repository release instructions and Git guidance'),
        ('who becomes host, what is shown', 'state transitions and displayed information'),
        ('CI jobs against .gitlab-ci.yml', 'CI jobs against the actual CI configuration'),
        ('tags by Orchestrator', 'tags by the release owner'),
        ('from clean dists per the crew page', 'from clean builds per the repository instructions'),
        (' (e.g. contrast in every theme)', ''),
        ('RE', r'4\. Fact-check before committing:[^\n]*', '4. Fact-check every changelog claim against code and configuration, citing evidence. Delegate independent read-only review where available; report unconfirmed claims.', 1),
        ('RE', r'6\. Add the versioning rule[^\n]*', '6. If the repository maintains release guidance, update its versioning and tagging policy there within the authorized scope.', 1),
        ('RE', r'- A full verify chain exceeds[^\n]*', '- If verification exceeds the configured foreground timeout, use a supported background job or run the checks separately.', 1),
        ('RE', r'- write_file refuses[^\n]*', '- Use a targeted patch or obtain a full read before replacing a file; never delete it to work around an overwrite guard.', 1),
    ],
}
