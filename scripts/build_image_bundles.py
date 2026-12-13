#!/usr/bin/env python3
"""Build downloadable bundles of the image-styles skill.

Produces, in the output directory:
  image-styles-chatgpt.zip   instructions.md + knowledge for a Custom GPT
  image-styles-gemini.zip    instructions.md + knowledge for a Gem
  image-styles.skill         the skill folder (without evals/) for Claude

Each chat bundle has:
  instructions.md            paste into the GPT/Gem instructions field
  knowledge/image-styles.md  catalog + generator notes + every style, merged
  knowledge/<style>-ref-*.*  master images, flattened

Zips are deterministic (sorted entries, fixed timestamps), so the same
sources always give byte-identical files.

Usage: python scripts/build_image_bundles.py [--out DIR] [--skill-dir DIR]
Exit code 1 on any problem (missing files, limits exceeded).
"""
import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXED_TIME = (2020, 1, 1, 0, 0, 0)
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp"}

# Platform limits. Check them when the platforms change their rules.
PLATFORMS = {
    "chatgpt": {"generator": "ChatGPT image generation (DALL·E / GPT image)",
                "max_instructions": 8000, "max_knowledge_files": 20},
    "gemini": {"generator": "Gemini image generation (Nano Banana)",
               "max_instructions": None, "max_knowledge_files": 10},
}


def add(zf: zipfile.ZipFile, arcname: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arcname, FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def merged_knowledge(skill: Path) -> str:
    refs = skill / "references"
    parts = [refs / "catalog.md", refs / "generators.md"]
    parts += sorted(p for p in refs.glob("*.md") if p.name not in {"catalog.md", "generators.md"})
    out = ["# Image styles library\n",
           "Generated from the assistant-skills repo; edit the sources, not this file.\n"]
    for p in parts:
        if not p.exists():
            raise FileNotFoundError(p)
        text = p.read_text(encoding="utf-8").strip()
        # Demote headings one level so every source sits under the library title.
        text = "\n".join("#" + line if line.startswith("#") else line for line in text.splitlines())
        out.append(f"\n<!-- source: references/{p.name} -->\n{text}\n")
    return "\n".join(out)


def master_images(skill: Path) -> list[tuple[str, Path]]:
    images = []
    for style_dir in sorted(p for p in (skill / "assets").iterdir() if p.is_dir()):
        for img in sorted(style_dir.iterdir()):
            if img.suffix.lower() in IMAGE_EXT:
                images.append((f"{style_dir.name}-{img.name}", img))
    return images


def build_chat_bundle(skill: Path, out: Path, platform: str) -> list[str]:
    cfg = PLATFORMS[platform]
    errors = []
    template = (skill / "assets" / "bundle-instructions.md").read_text(encoding="utf-8")
    instructions = template.replace("{generator}", cfg["generator"])
    if cfg["max_instructions"] and len(instructions) > cfg["max_instructions"]:
        errors.append(f"{platform}: instructions {len(instructions)} chars > {cfg['max_instructions']}")
    images = master_images(skill)
    n_files = 1 + len(images)
    if n_files > cfg["max_knowledge_files"]:
        errors.append(f"{platform}: {n_files} knowledge files > {cfg['max_knowledge_files']}")
    target = out / f"image-styles-{platform}.zip"
    with zipfile.ZipFile(target, "w") as zf:
        add(zf, "instructions.md", instructions.encode("utf-8"))
        add(zf, "knowledge/image-styles.md", merged_knowledge(skill).encode("utf-8"))
        for name, path in images:
            add(zf, f"knowledge/{name}", path.read_bytes())
    print(f"{target.name}: instructions {len(instructions)} chars, {n_files} knowledge files")
    return errors


def build_skill_package(skill: Path, out: Path) -> None:
    target = out / "image-styles.skill"
    skip = {"evals", "__pycache__", "node_modules"}
    with zipfile.ZipFile(target, "w") as zf:
        for path in sorted(skill.rglob("*")):
            rel = path.relative_to(skill)
            if path.is_file() and not skip & set(rel.parts):
                add(zf, f"{skill.name}/{rel.as_posix()}", path.read_bytes())
    print(f"{target.name}: done")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=ROOT / "out", help="output directory (default: out/)")
    ap.add_argument("--skill-dir", type=Path, default=ROOT / "skills" / "image-styles",
                    help="skill folder (default: skills/image-styles)")
    args = ap.parse_args()
    skill = args.skill_dir.resolve()
    if not (skill / "SKILL.md").exists():
        print(f"error: {skill} is not a skill folder", file=sys.stderr)
        return 1
    args.out.mkdir(parents=True, exist_ok=True)
    errors = []
    try:
        for platform in PLATFORMS:
            errors += build_chat_bundle(skill, args.out, platform)
        build_skill_package(skill, args.out)
    except FileNotFoundError as e:
        errors.append(f"missing file: {e}")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
