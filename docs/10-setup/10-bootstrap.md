# Bootstrap

classification: [ATTN-PUBLIC]

- **Scope:** What are the first steps to a working Hermes install and a first profile?
- **Keywords:** install, first profile, bootstrap, provider, gateway
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** Hermes documentation pages linked below (installation, profiles, messaging); `hermes profile create --help` and `hermes gateway --help` on v1.0.2.

Last verified on Hermes v1.0.2 (2026-12-13).

This page lists steps and where each is documented. Install text, provider sign-up and Discord basics are not copied here.

## Steps

1. **Install Hermes.** Follow [Installation](https://hermesagent.com/docs/getting-started/installation) for your OS (desktop bundle, source installer or another distribution). Check the result with `hermes --version`.
2. **Connect a model provider** for the default profile, as the installation guide describes. Provider sign-up is the provider's own documentation.
3. **Run one test turn:** `hermes chat -q "Reply with OK"`. This smoke-tests the effective route for one query. Check the actual provider and model to establish that the intended route answered; it does not prove a gateway or another profile works. See [configuration](https://hermesagent.com/docs/user-guide/configuration). (`-q` is the single-query option of `hermes chat`; checked with `hermes chat --help`.)
4. **Create the first extra profile** if you want more than one agent: `hermes profile create <PROFILE> --clone --description "<role duties>"`. `--clone` copies config, `.env`, `SOUL.md` and skills and leaves bot tokens and allowlists behind. See [Profiles](https://hermesagent.com/docs/user-guide/profiles) and [multi-profile crew](40-multi-profile-crew.md).
5. **Pick the variant.**
   - No messaging: stay on the CLI or desktop app and read [Hermes only](20-hermes-only.md).
   - Discord: read [Hermes + Discord](30-hermes-discord.md). The gateway is documented under [Messaging Gateway](https://hermesagent.com/docs/user-guide/messaging); `hermes gateway setup` is the guided route for the first bot.

## Where things live

Hermes keeps its data in one home directory, written `<HERMES_HOME>` in these pages. The default profile is that directory; every other profile is `<HERMES_HOME>/profiles/<PROFILE>/` with its own `config.yaml`, `.env`, `SOUL.md`, skills, memories, hooks and logs. Secrets (`.env`, `auth.json`) are never copied into this repository.

## To verify

- The exact install command differs per OS and release; take it from the installation guide, not from this page.
