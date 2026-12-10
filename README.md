Birding Illinois Agree Bot
==========================

A Discord bot for the Birding Illinois server. It welcomes new members, handles them agreeing to the rules and sets their nickname.

Kudos to [@oliverburrus](https://github.com/oliverburrus/) for initially writing it.

**Looking for the eBird Rarities Bot?** It used to live here. It's now Naturalist Observations, from [Naturalist-Bots/naturalist-bots](https://github.com/Naturalist-Bots/naturalist-bots), which any server can request access to or self-host.

Development
-----------

### Upgrading dependencies

Use the same Python version as the [Dockerfile](Dockerfile):

```sh
cd birding_il_bots/
pip install pip-tools
pip-compile --upgrade
```

### Running locally

The bot reads its token from `DISCORD_AGREE_BOT_TOKEN`, or from the secret `birding-il-agree-bot-token` in the Secret Manager project named by `SECRET_MANAGER_PROJECT`. Google Cloud credentials are needed either way. Use a test app's token: a second copy running on the real one handles every event twice.

```sh
export DISCORD_AGREE_BOT_TOKEN=...
python -m birding_il_bots.main
```

### Deploying

Every push to `main` publishes `ghcr.io/mdjnewman/birding-il-bots`. Nothing deploys automatically: the hosted bot runs a pinned image and is updated with the Deploy workflow in the private Naturalist Bots infra repo.
