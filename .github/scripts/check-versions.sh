#!/usr/bin/env bash
# Fails if Claude plugin.json, marketplace.json, and Antigravity plugin.json disagree on the plugin version.
set -euo pipefail
claude_plugin=$(jq -r .version plugins/job-search-automator/.claude-plugin/plugin.json)
agy_plugin=$(jq -r .version plugins/job-search-automator/plugin.json)
market=$(jq -r '.plugins[] | select(.name=="job-search-automator") | .version' .claude-plugin/marketplace.json)
if [[ "$claude_plugin" != "$market" || "$agy_plugin" != "$market" ]]; then
  echo "::error::Version mismatch: .claude-plugin/plugin.json=$claude_plugin plugin.json=$agy_plugin marketplace.json=$market"
  exit 1
fi
if ! grep -qE "^${claude_plugin//./\\.}:" README.md; then
  echo "::warning::README.md has no '## Version' line for $claude_plugin"
fi
echo "Version $claude_plugin is consistent across all 3 manifests."
