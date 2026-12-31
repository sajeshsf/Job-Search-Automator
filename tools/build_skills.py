#!/usr/bin/env python3
"""Package every skill as a folder and zip that work on their own.

The plugin keeps one copy of each shared file. AI tools that take one skill at a
time (ChatGPT, Gemini) need everything inside the skill's folder, so this script
copies the files a skill points to, directly or through another file, into its
references/ folder and rewrites the links.

  python3 tools/build_skills.py            build into dist/ and print a report
  python3 tools/build_skills.py --strict   also fail on warnings

It also writes dist/packs/: one zip per pack of packs.json with its skills as
folders, and all-skills.zip with every single zip, ready to upload one by one.
"""
import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ROOT_TOKEN = "${CLAUDE_PLUGIN_ROOT}/"
LINK = re.compile(r"(?:\$\{CLAUDE_PLUGIN_ROOT\}/)?(?:\.\./)*[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*\.(?:md|js|csv)\b")
MAX_DESCRIPTION = 200   # Codex lists all skills in about 8,000 characters
MAX_WORDS = 3000        # CLAUDE.md
MAX_FILES = 16          # below Copilot Cowork's 20, the lowest limit of the tools checked
MAX_PACKAGE_WORDS = 20000  # everything in a packaged skill, scripts included
# Shared files that another shared file may point to. All others must stand alone:
# otherwise a small skill drags in files it never uses, one link after the other.
BASE_FILES = {"files.md", "job-record.md", "profile.md", "collector.js", "collector.md"}
SETTINGS_FILE = "config.md"
ALL_SETTINGS = {"job-search-setup", "tracker-sheet"}  # these write every setting
SETTING_ROW = re.compile(r"^\| (`[a-z_0-9]+`(?:, `[a-z_0-9]+`)*) \|.*\n", re.M)


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fields = {}
    for line in match.group(1).splitlines() if match else []:
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key] = value.strip().strip('"').replace('\\"', '"')
    return fields


def owner(path, plugin):
    """The skill a file belongs to, or None for a shared file."""
    parts = path.relative_to(plugin).parts
    return parts[1] if parts[0] == "skills" and len(parts) > 2 else None


def resolve(link, source, plugin):
    """Find the plugin file a link means. None: not a plugin file."""
    if link.startswith(ROOT_TOKEN):
        return plugin / link[len(ROOT_TOKEN):]
    places = [source.parent / link, plugin / link, plugin / "references" / link]
    skill = owner(source, plugin)
    if skill:
        places.insert(0, plugin / "skills" / skill / link)
    for place in places:
        if place.is_file():
            return place.resolve()
    # "the scan skill's `references/sheet-views.md`": look in the other skills
    found = [p for p in plugin.glob("skills/*/references/*") if p.name == Path(link).name]
    return found[0].resolve() if len(found) == 1 else None


def used_settings(text, others):
    """The settings list with only the rows that the skill's other files name."""
    def keep(row):
        names = re.findall(r"`([a-z_0-9]+)`", row.group(1))
        return row.group(0) if any(re.search(rf"\b{name}\b", others) for name in names if name != "search") \
            or ("search" in names and "`search`" in others) else ""
    return SETTING_ROW.sub(keep, text).replace("\n## Reading", "\nOnly the settings this skill uses are listed here.\n\n## Reading", 1)


def build(skill_dir, plugin, out):
    skill, errors, warnings, needs = skill_dir.name, [], [], set()
    target = out / skill
    names, queue, done = {}, [(skill_dir / "SKILL.md").resolve()], {}

    def place(path):
        name = "SKILL.md" if path == queue_start else f"references/{path.name}"
        if names.setdefault(name, path) != path:
            errors.append(f"two different files are both named {name}")
        return name

    def shared(path):
        return owner(path, plugin) is None

    queue_start = queue[0]
    while queue:
        path = queue.pop()
        if path in done:
            continue

        def rewrite(match):
            link = match.group(0)
            if Path(link).name == "README.md":
                return link
            hit = resolve(link, path, plugin)
            if hit is None:
                return link
            if not hit.is_file():
                errors.append(f"{path.name} links to a missing file: {link}")
                return link
            if hit.name == "SKILL.md":
                if hit.parent.name != skill:
                    needs.add(hit.parent.name)
                    return f"{hit.parent.name}/SKILL.md"
                return "SKILL.md"
            if hit != path and shared(path) and shared(hit) and hit.name not in BASE_FILES:
                warnings.append(f"shared file {path.name} points to shared file {hit.name}: name it in SKILL.md instead")
            queue.append(hit)
            return place(hit)

        text = path.read_text(encoding="utf-8")
        # Code is copied as it is: a rewrite could break it.
        if path.suffix == ".md":
            text = LINK.sub(rewrite, text)
            # A folder rather than a file: everything copied is in references/
            text = re.sub(re.escape(ROOT_TOKEN) + r"(?:[\w-]+/)*", "references/", text)
        done[path] = text
        place(path)

    settings = plugin.resolve() / "references" / SETTINGS_FILE
    if settings in done and skill not in ALL_SETTINGS:
        done[settings] = used_settings(done[settings], "\n".join(
            t for p, t in done.items() if p.name not in (SETTINGS_FILE, "files.md")))

    for path, text in done.items():
        file = target / place(path)
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    main = done[queue_start]
    fields = frontmatter(main)
    if fields.get("name") != skill:
        errors.append("the name in SKILL.md is not the folder's name")
    size = len(fields.get("description", ""))
    if not 0 < size <= 1024:
        errors.append(f"description has {size} characters (1 to 1024 allowed)")
    elif size > MAX_DESCRIPTION:
        warnings.append(f"description has {size} characters (aim for {MAX_DESCRIPTION})")
    if len(main.split()) > MAX_WORDS:
        warnings.append(f"SKILL.md has over {MAX_WORDS} words")
    if len(done) > MAX_FILES:
        warnings.append(f"{len(done)} files (aim for {MAX_FILES} at most)")
    borrowed = sorted({owner(p, plugin) for p in done} - {None, skill})
    words = sum(len(t.split()) for t in done.values())
    if words > MAX_PACKAGE_WORDS:
        warnings.append(f"{words} words in all files (aim for {MAX_PACKAGE_WORDS} at most)")
    if borrowed:
        warnings.append("uses files of other skills: " + ", ".join(borrowed))
    if needs:
        warnings.append("opens other skills: " + ", ".join(sorted(needs)))

    with zipfile.ZipFile(out / f"{skill}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(target.rglob("*")):
            if file.is_file():
                archive.write(file, file.relative_to(out))  # the Claude app wants the skill folder inside the zip
    return {"files": len(done), "words": words, "errors": errors, "warnings": warnings}


def build_packs(packs, out):
    """Zip the built skills by pack, and all the single zips together."""
    folder = out / "packs"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    for pack, skills in packs.items():
        with zipfile.ZipFile(folder / f"{pack}-pack.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            for skill in skills:
                for file in sorted((out / skill).rglob("*")):
                    if file.is_file():
                        archive.write(file, file.relative_to(out))
    with zipfile.ZipFile(folder / "all-skills.zip", "w") as archive:
        for skill in sorted(s for skills in packs.values() for s in skills):
            archive.write(out / f"{skill}.zip", f"{skill}.zip")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--plugin", type=Path, default=REPO / "plugins/job-search-automator")
    parser.add_argument("--out", type=Path, default=REPO / "dist")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    plugin, bad = args.plugin.resolve(), False
    args.out.mkdir(parents=True, exist_ok=True)
    for file in sorted(plugin.glob("skills/*/SKILL.md")):
        shutil.rmtree(args.out / file.parent.name, ignore_errors=True)
        report = build(file.parent, plugin, args.out)
        print(f"{file.parent.name}: {report['files']} files, {report['words']} words")
        for kind in ("errors", "warnings"):
            for line in dict.fromkeys(report[kind]):
                print(f"  {kind[:-1]}: {line}")
        bad = bad or bool(report["errors"]) or (args.strict and bool(report["warnings"]))
    if plugin == (REPO / "plugins/job-search-automator").resolve():
        build_packs(json.loads((REPO / "tools/packs.json").read_text(encoding="utf-8")), args.out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
