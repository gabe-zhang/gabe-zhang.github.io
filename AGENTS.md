# CV updates

When changing CV content in `_data/cv.yml`, follow the [sync-cv skill](.agents/skills/sync-cv/SKILL.md) to update the OneDrive Word source and both PDF copies in the same task.

# Site screenshots

Start the local preview with `docker compose up -d jekyll` if it is down.
Run `uv run bin/screenshot-site.py /projects/` to capture desktop and mobile
screenshots. Use `--selector` to capture a single component or `--full-page`
to capture the whole page. Open the PNG paths printed by the command.

The script uses an installed Chrome or Chromium. On a machine without either,
run `uv run --with playwright==1.66.1 playwright install chromium` once.
