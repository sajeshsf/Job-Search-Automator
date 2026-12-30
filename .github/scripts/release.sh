#!/usr/bin/env bash
# Creates a git tag and GitHub Release for every plugin version that doesn't have one yet.
# The current version is tagged at HEAD. Past versions without a tag are backfilled at the
# first commit where plugin.json reached them. Notes come from the README "## Version" line.
# Set DRY_RUN=1 to print what would happen without creating anything.
set -euo pipefail

MANIFEST=plugins/job-search-automator/.claude-plugin/plugin.json
PLUGIN_DIR=plugins/job-search-automator
OUT=$(mktemp -d)

current=$(jq -r .version "$MANIFEST")
declare -A seen=()

for commit in $(git log --reverse --format=%H -- "$MANIFEST"); do
  version=$(git show "$commit:$MANIFEST" | jq -r .version)
  [[ -n "${seen[$version]:-}" ]] && continue
  seen[$version]=1
  tag="v$version"

  if git ls-remote --exit-code --tags origin "refs/tags/$tag" >/dev/null 2>&1; then
    echo "$tag already exists, skipping."
    continue
  fi

  # The newest version is released from the tip of the branch, so a pull request merged with
  # several commits still ships whole. Older versions keep their first commit.
  [[ "$version" == "$current" ]] && commit=$(git rev-parse HEAD)

  line=$(git show "$commit:README.md" | grep -E "^${version//./\\.}:" | head -1 || true)
  summary=${line#*: }
  summary="${summary^}"
  [[ -z "$line" ]] && summary="Release $version."
  notes="$OUT/notes-$version.md"
  {
    echo "$summary"
    echo
    echo "## Install"
    echo
    echo '```'
    echo "/plugin marketplace add ${GITHUB_REPOSITORY:-sajeshsf/job-search-automator}"
    echo "/plugin install job-search-automator@sajeshsf-plugins"
    echo '```'
    echo
    echo "The attached zip is the plugin folder at this version."
  } > "$notes"

  zip="$OUT/job-search-automator-$version.zip"
  git archive --format=zip --prefix=job-search-automator/ -o "$zip" "$commit:$PLUGIN_DIR"

  # The newest version also ships the skills packaged on their own, by pack and one by one.
  extra=()
  if [[ "$version" == "$current" && -f tools/build_skills.py ]]; then
    python3 tools/build_skills.py --out "$OUT/skills" > /dev/null
    extra=("$OUT"/skills/packs/*.zip)
    {
      echo
      echo "Want only some skills? The \`-pack\` zips hold one pack each, as folders for \`~/.claude/skills/\`. \`all-skills.zip\` holds one zip per skill, to upload one at a time."
    } >> "$notes"
  fi

  latest=false
  [[ "$version" == "$current" ]] && latest=true

  echo "Releasing $tag at ${commit:0:7} (latest=$latest)"
  if [[ "${DRY_RUN:-0}" == "1" ]]; then
    sed 's/^/    /' "$notes"
    unzip -l "$zip" | tail -1
    printf '    %s\n' "${extra[@]##*/}"
    continue
  fi
  gh release create "$tag" "$zip" "${extra[@]}" \
    --target "$commit" \
    --title "$tag" \
    --notes-file "$notes" \
    --latest="$latest"
done
