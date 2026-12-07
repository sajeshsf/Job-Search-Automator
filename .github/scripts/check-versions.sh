#!/usr/bin/env bash
# Fails if plugin.json and marketplace.json disagree on the plugin version.
set -euo pipefail
plugin=$(jq -r .version plugins/job-search-automator/.claude-plugin/plugin.json)
market=$(jq -r '.plugins[] | select(.name=="job-search-automator") | .version' .claude-plugin/marketplace.json)
if [[ "$plugin" != "$market" ]]; then
  echo "::error::Version mismatch: plugin.json=$plugin marketplace.json=$market"
  exit 1
fi
if ! grep -qE "^${plugin//./\\.}:" README.md; then
  echo "::warning::README.md has no '## Version' line for $plugin"
fi
echo "Version $plugin is consistent."
