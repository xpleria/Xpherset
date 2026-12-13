# Live setup inventory (I1)

classification: [ATTN-PUBLIC]

- **Scope:** What does the live Hermes setup contain, as key names and placeholders only?
- **Keywords:** inventory, profiles, skills, hooks, cron, config keys, Discord, crew tests
- **Status:** forge: active
- **Updated:** 2026-12-13
- **Sources:** read-only collection by the Junior Developer on 2026-12-13 (`hermes --version`, profile skill trees, hook and cron folders, config key names, crew address book structure, crew test runs); audited by the Orchestrator.

Sanitized. Placeholders: <HERMES_HOME> (the live Hermes data root), <PROFILE> (a profile directory under <HERMES_HOME>/profiles/), <GUILD_ID>, <WORKSPACE>. No values from config, env, auth, tokens, state or logs were read.

Profiles: default (the Orchestrator's own profile) plus six named profiles: chief-of-staff, junior-developer, lead-engineer, researcher, senior-developer, senior-expert.

## 1. Hermes version

- Hermes Agent v1.0.2 (2026.9.24), channel stable, local revision 750c82d8c6ea, install method: git (<HERMES_HOME>/hermes-agent).
- Checked with `hermes --version`, 2026-12-13.

## 2. Skills

Bundled (upstream) skills: 185 SKILL.md directories exist in the upstream trees (<HERMES_HOME>/hermes-agent/skills and optional-skills). Each profile has 59 bundled skills, listed in its `skills/.bundled_manifest`.

Owner-candidate skills: a skill is counted as owner-authored when all three hold:
1. its directory name is not in the profile's `.bundled_manifest`;
2. its name does not appear in the upstream skill trees;
3. it is not recorded in the skills hub lock (`skills/.hub/lock.json`).

Rule 3 found no hub-installed skills, so this is a heuristic. Provenance for the higgsfield-* and similar skills is not verified; the owner should confirm which entries he wrote.

Per-profile counts (total SKILL.md / bundled / owner-candidate): default 107/59/48; chief-of-staff 108/59/49; junior-developer 108/59/49; lead-engineer 106/59/47; researcher 108/59/49; senior-developer 110/59/51; senior-expert 106/59/47.

Union of owner-candidate skills, 56 names (category | name | profiles; "all" = all 7 profiles):

- (flat) | project-b-release-branch-run | all
- (flat) | project-b-rules-consolidation-orchestration | all
- (flat) | godot-responsive-ui | all
- (flat) | legacy-app-documentation | researcher
- (flat) | msbuild-nearest-props-wins | all
- (flat) | project-a-unreal-build-capture-pitfalls | senior-developer
- autonomous-ai-agents | agent-crew | all
- creative | blender-lowpoly | all
- creative | game-hint-text-design | all
- creative | project-d-art-style-loop | all
- dotnet | project-g-build | all
- higgsfield | higgsfield-brandkit | all
- higgsfield | higgsfield-faceless-video | all
- higgsfield | higgsfield-generate | all
- higgsfield | higgsfield-marketplace-cards | all
- higgsfield | higgsfield-product-photoshoot | all
- higgsfield | higgsfield-soul-id | all
- higgsfield | higgsfield-video-explainer | all
- higgsfield | higgsfield-websites | all
- higgsfield | higgsfield-youtube-thumbnail | all
- productivity | chief-of-staff-office | chief-of-staff
- research | reading-sources-for-model-docs | all
- software-development | agent-docs-progress-notes | all
- software-development | angular-scoped-css-probe | senior-developer
- software-development | codebase-assessment | all
- software-development | colyseus-angular-workspace-setup | all
- software-development | project-c-deploy | all
- software-development | derived-spec-documentation | all
- software-development | design-before-implementation | all
- software-development | design-decision-intake | all
- software-development | docs-hub-alignment-migration | all
- software-development | dotnet-library-documentation | all
- software-development | ftp-deploy-manual-curl | all
- software-development | game-map-from-open-geodata | all
- software-development | project-b-forge-item-workflow | all
- software-development | project-b-networking-tests | senior-developer
- software-development | git-push-and-verify | all
- software-development | godot-adaptive-font-scaling | all
- software-development | godot-game-engine | all
- software-development | godot-release-timing-probe | all
- software-development | godot-web-deploy | all
- software-development | image-object-masks | chief-of-staff, default
- software-development | image-region-color-profiling | junior-developer
- software-development | legacy-site-replacement | all
- software-development | orchestrated-handoff-completion | all
- software-development | orchestrator-roadmap-planning | all
- software-development | owner-idea-capture | all
- software-development | playwright-two-context-e2e | all
- software-development | project-wide-rename | all
- software-development | proven-techniques-first | all
- software-development | safe-code-revert | all
- software-development | semver-release-prep | senior-developer
- software-development | technical-plan-review | all
- software-development | project-a-implementer-workflow | junior-developer, researcher
- software-development | unreal-engine-projects | all
- software-development | project-d-species-tier-workflow | all

Hermes profile skill directories per profile: `<HERMES_HOME>/profiles/<PROFILE>/skills/`.

## 3. Hooks, cron, plugins

Hooks:
- default: `crew-turn-end`, events `agent:start`, `agent:end`.
- junior-developer, lead-engineer, researcher, senior-developer, senior-expert: `crew-turn-end`, same events.
- chief-of-staff: no hooks.

Cron jobs (name | schedule | enabled | purpose). Prompts and script bodies not recorded.
- default (3 jobs, all disabled, one-shot):
  - "Researcher resume after provider reset" | once, 2026-12-08 | no | resume a researcher task after a provider reset (no-agent script job).
  - "project-d stall check" (one job, one-shot, relative 120 min) | once | no | check a stalled crew task.
  - "Remind owner: Windows Defender exclusion" | once, 2026-12-12 18:00 | no | owner reminder.
- chief-of-staff (3 jobs):
  - "Free-model watch (daily, Ember)" | 0 3 * * * | yes | daily check of free-model availability (no-agent script job).
  - "Qwen4 night benchmark (one-shot)" | once, 2026-12-14 00:05 | yes | benchmark run (no-agent script job).
  - "Qwen4 night benchmark report (one-shot)" | once, 2026-12-14 07:05 | yes | report on that benchmark (no-agent script job).
- Other named profiles: no `cron/jobs.json`.

Plugins (directory under <PROFILE>/plugins; enabled per config `plugins.enabled`):
- default: advanced-delegation, google, hermes-mobile-app-connector, tavily-plugin (enabled); homeassistant (installed, not enabled).
- chief-of-staff: advanced-delegation, google, hermes-mobile-app-connector, qqbot, weixin (enabled); homeassistant (installed, not enabled).
- junior-developer, lead-engineer, researcher, senior-developer, senior-expert: advanced-delegation, google, hermes-mobile-app-connector, qqbot, weixin (enabled); homeassistant (installed, not enabled).
- `plugins.disabled` is empty in every profile.

## 4. config.yaml key tree (key names only)

Per-profile key-path counts: default 242; chief-of-staff 233; junior-developer 230; lead-engineer 233; researcher 229; senior-developer 230; senior-expert 228. Union tree below; `<name>` marks dynamic keys.

```
_config_version
_default_plugins_installed[]
_left_core_installed[]
_left_core_scoped[]
agent: fast_auto_seconds, max_turns, personalities, reasoning_effort, service_tier, verbose
auth: adopt_external_logins, codex_login_flow
auxiliary.<task>.{model, provider}   (approval, compression, curator, kanban_decomposer, mcp, profile_describer, skills_hub, title_generation, triage_specifier, vision)
browser: cloud_provider, headed, inactivity_timeout, use_real_profile
code_execution: max_tool_calls, timeout
compression: checkpoint_required, codex_app_server_auto, codex_gpt55_autoraise, codex_responses_compact_threshold, codex_responses_native, enabled, hygiene_max_turn_hold_seconds, idle_compact_after_seconds, max_attempts, min_tail_user_messages, model_thresholds.<model>, proactive_prune_min_reclaim_tokens, proactive_prune_min_result_chars, proactive_prune_tokens, progress_notices, protect_first_n, protect_last_n, target_ratio, threshold, threshold_tokens
cron: catch_up_missed
database: journal_mode
delegation: backend, backends.model_map.{default, options[]}, model, provider, reasoning_effort
discord: allow_bots, allowed_channels, ignored_channels, require_mention
display: background_process_notifications, bell_on_complete, bell_on_prompt, busy_input_mode, cleanup_progress, compact, in_app_tips, in_app_tours, skin, streaming, suppress_warning_notifications
fallback_providers[]
gateway: allow_all_users, api_server.{history_tool_output_max_chars, max_concurrent_runs}, auto_multiplex_migration,
  bot_loop_guard.{enabled, bot_replies_expect_reply, cooldown_seconds, max_events, max_hops, window_seconds},
  delivery_ledger, loop_watchdog, loop_watchdog_max_strikes, loop_watchdog_probe_interval_s, loop_watchdog_probe_timeout_s,
  max_inbound_media_bytes, media_delivery_allow_dirs[], message_timestamps.enabled, multiplex_profiles, platform_connect_timeout,
  profile_routes[], respawn_storm.{max_starts, window_seconds}, restart_loop_guard.{max_gap_seconds, max_restarts, window_seconds},
  scale_to_zero.idle_timeout_minutes, service_install_choice, signal_interrupt_grace_timeout, startup_watchdog, startup_watchdog_timeout_seconds,
  strict, trust_env, trust_recent_files, trust_recent_files_seconds, write_sessions_json
group_sessions_per_user
image_gen: provider
kanban: review_dispatch
known_builtin_toolsets.discord[]
known_plugin_toolsets.{acp, discord, webhook}[]
max_concurrent_sessions
mcp_servers.<server>.{args, command, connect_timeout, enabled, env.<VAR>, headers.<HEADER>, auth, sampling.enabled, timeout, url}
  (servers: blender, higgsfield, render, tripo, unreal-engine)
memory: memory_char_limit, memory_enabled, nudge_interval, user_char_limit, user_profile_enabled
moa: aggregator.{model, provider}, degraded_reference_policy, enabled, fanout, reference_models[], presets.<preset>.{aggregator, degraded_reference_policy, enabled, fanout, reference_models[]}
model: api_mode, base_url, default, provider
onboarding.seen.{busy_input_prompt, profile_build_offered}
platform_toolsets.<platform>[]   (cli, discord, google_chat, homeassistant, qqbot, signal, slack, teams, telegram, whatsapp, yuanbao)
platforms.discord.{enabled, home_channel.{chat_id, name, platform, scope_id, user_id}}
plugins: clone_timeout_seconds, disabled[], enabled[]
prompt_caching: cache_ttl
runtime: nofile_soft_limit
sessions: auto_prune, min_interval_hours, min_vacuum_interval_days, retention_days, vacuum_after_prune
skills: creation_nudge_interval, disabled[]
streaming: enabled
stt: enabled, language, local.model, openai.{language, max_retries, model, timeout}, provider
telemetry.shared_metrics.{enabled, offer_version, send}
terminal: backend, container_cpu, container_disk, container_memory, container_persistent, cwd, docker_mount_cwd_to_workspace, home_mode, lifetime_seconds, timeout
tool_loop_guardrails: hard_stop_enabled, non_interactive_hard_stop_enabled, warnings_enabled, hard_stop_after.{exact_failure, idempotent_no_progress, same_tool_failure}, warn_after.{exact_failure, idempotent_no_progress, same_tool_failure}
tts: provider
updates: backup_keep, check, non_interactive_local_changes, pre_update_backup
web: backend
```

Stated enum values (non-identifying): `discord.allow_bots` = `mentions` and `display.busy_input_mode` = `steer` in all seven profiles. Booleans: `gateway.bot_loop_guard.enabled` = true in all seven profiles.

Bot-to-bot loop limit: key `gateway.bot_loop_guard.max_hops` (numeric; value not recorded). Companion keys: `window_seconds`, `max_events`, `cooldown_seconds`, `bot_replies_expect_reply`.

## 5. Discord structure (placeholders)

Guild: <GUILD_ID>. Bot per role (from the crew address book; each role's bot is its own Discord application):
- default -> <ORCHESTRATOR_BOT>
- senior-expert -> <SENIOR_EXPERT_BOT>
- lead-engineer -> <LEAD_ENGINEER_BOT>
- senior-developer -> <SENIOR_DEVELOPER_BOT>
- researcher -> <RESEARCHER_BOT>
- junior-developer -> <JUNIOR_DEVELOPER_BOT>
- chief-of-staff -> <CHIEF_OF_STAFF_BOT>

Projects, each with a channel <PROJECT>_CHANNEL and per-role threads <PROJECT>_THREAD_<ROLE>. Projects (names replaced by placeholders; nine in total): PROJECT_A, PROJECT_B, PROJECT_C, PROJECT_D, PROJECT_E, PROJECT_F, PROJECT_G, PROJECT_H, PROJECT_I.

Per-profile channel rules (config `discord.*`):
- default (<ORCHESTRATOR_BOT>): `allowed_channels` unset; `ignored_channels` lists 22 entries: threads of the other six roles in PROJECT_A (5), PROJECT_B (4), PROJECT_C (2), PROJECT_D (3), PROJECT_E (2), PROJECT_F (1), PROJECT_I (4), plus the Chief of Staff's home channel (intentional: keeps the Orchestrator out of it; the address book lists only crew threads).
- chief-of-staff (<CHIEF_OF_STAFF_BOT>): `require_mention` = false; `allowed_channels` = the Chief of Staff's home channel; `ignored_channels` unset.
- junior-developer (<JUNIOR_DEVELOPER_BOT>): `require_mention` = true; `allowed_channels` = own threads in 7 projects (PROJECT_A, PROJECT_B, PROJECT_C, PROJECT_D, PROJECT_E, PROJECT_F, PROJECT_I).
- lead-engineer (<LEAD_ENGINEER_BOT>): `require_mention` = true; `allowed_channels` = own threads in PROJECT_A, PROJECT_B.
- researcher (<RESEARCHER_BOT>): `require_mention` = true; `allowed_channels` = own threads in PROJECT_A, PROJECT_B, PROJECT_D, PROJECT_I.
- senior-developer (<SENIOR_DEVELOPER_BOT>): `require_mention` = true; `allowed_channels` = own threads in PROJECT_A, PROJECT_B, PROJECT_C, PROJECT_D, PROJECT_E, PROJECT_I.
- senior-expert (<SENIOR_EXPERT_BOT>): `require_mention` = true; `allowed_channels` = own thread in PROJECT_A.

Note: `ignored_channels` and `allowed_channels` were read as the sets above; the presence of `ignored` on default and `allowed` elsewhere is the setup as configured, not a claim about Discord-side permissions.

## 6. Crew scripts and tests

Directory: <HERMES_HOME>/crew/
- Scripts: crew_presence.py, crew_send.py, crew_stalled.py, crew_status.py, install_crew_rules.py.
- Subdirectories: hook/, presence/, state/, logs/, backups/ (not opened), tests/.
- Address book: addresses.json (plus backup copies; not opened beyond structure).

Tests: tests/check_dry_run.py, test_handler.py, test_recheck.py, test_send_d.py, test_stalled.py, test_status.py, test_turn_format.py. Also tests/merge-report.md and a status fixture directory (not test files).

Invocation: the test files are standalone scripts (not a unittest discovery run). Each was run as `PYTHONPATH=<HERMES_HOME>/crew python3 -B tests/<file>` from <HERMES_HOME>/crew, Python 3.14.9.
`python3 -m unittest discover -s tests` fails with "Start directory is not importable" (tests/ has no __init__.py).

Results, exactly as printed:
- test_recheck.py: exit 0; `Ran 3 tests in 0.092s` / `OK`
- test_status.py: exit 0; `Ran 14 tests in 2.454s` / `OK`
- test_send_d.py: exit 0; PASS lines only (no summary line): "PASS turn log fallback and presence priority", "PASS partial delivery failure yields nonzero and continues", "PASS idle recipient with waking background job is delivered (stub)"
- test_turn_format.py: exit 0; PASS line only: "PASS new-format parsing ..."
- test_stalled.py: exit 1; `Ran 7 tests in 0.317s` / `FAILED (failures=2, errors=5)`; failing: test_empty, test_stubbed_delivery_and_dry_run (FAIL); test_later_start_working, test_projects_are_isolated, test_report_closes, test_stalled_after_end, test_waiting_and_override (ERROR)
- test_handler.py: exit 1; `FileNotFoundError` for a path under tests/ named handler.py (script expects a file not present in tests/)
- check_dry_run.py: exit 1; `AssertionError` at its returncode assertion (dry-run subprocess returned non-zero)

Not investigated further (junior task scope).

## Open items

1. Resolved 2026-12-13: the two unmatched channel entries are one channel, the Chief of Staff's home channel (owner confirmed; intentional).
2. Owner-skill provenance is heuristic (see section 2).
3. Crew test status: test_stalled.py (2 failures, 5 errors), test_handler.py (missing file), check_dry_run.py (assertion) fail on the current tree. Results are as run, not diagnosed.
4. Credentials, auth and state files were not read; no secret values appear here.
