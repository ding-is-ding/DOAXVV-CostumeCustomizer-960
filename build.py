"""Build a local CC960 overlay from the matching 480-slot framework."""
import argparse
import hashlib
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
BODIES = ("Common", "Honoka", "Marie")
PREFIX = r"\Mods\Costumes\CostumeCustomizer" + "\\"
OUTPUT = ROOT / "CC960-output"


def checked_files(group, folder):
    """Use exact bytes so a different or customised release fails closed."""
    data = {}
    for line in (ROOT / "checksums.txt").read_text(encoding="ascii").splitlines():
        kind, digest, name = line.split(" ", 2)
        if kind != group:
            continue
        contents = (folder / name).read_bytes()
        if hashlib.sha256(contents).hexdigest() != digest:
            raise ValueError(f"{group} mismatch for {name}. See docs/GUIDE.md.")
        data[name] = contents
    return data


def make_tree(name, first=1, last=960, pad="  "):
    """Select a saved pack in at most ten comparisons."""
    if first == last:
        return f"{pad}run = CommandList{PREFIX}{first:02d}\\{name}\\Select\n"
    split = (first + last + 1) // 2
    return (
        f"{pad}; {first} - {last}\n"
        f"{pad}if $currentPack < {split}\n"
        + make_tree(name, first, split - 1, pad + "  ")
        + f"{pad}else\n"
        + make_tree(name, split, last, pad + "  ")
        + f"{pad}endif\n"
    )


def more_pages(match):
    """Extend the final branch of a cursor, listing or page-label table."""
    original = match.group()
    blocks = [original]
    for page in range(20, 40):
        block = original.replace("currentPage == 19", f"currentPage == {page}")
        if "Resource2DLeftMenuPage" in block:
            block = block.replace("MenuPage19", f"MenuPage{page}")
        else:
            delta = (page - 19) * 24
            block, count = re.subn(
                r"(?<=CostumeCustomizer\\)\d+(?=\\)|(?<=\$currentPack = )\d+",
                lambda slot: str(int(slot.group()) + delta),
                block,
            )
            if count != 48:
                raise ValueError("Unexpected layout in the final 24-slot grid.")
        blocks.append(block)
    return "".join(blocks)


def expand(name, raw):
    text = raw.decode("ascii").replace("\r\n", "\n")
    text = text.replace("global $maxPages = 20", "global $maxPages = 40")
    text = text.replace("$currentPage > 19", "$currentPage > 39")
    start = text.index("  ; Binary Search Tree for Selection")
    end = text.index("[CommandListSaveOption]", start)
    text = text[:start] + "  ; Binary Search Tree for Selection" + make_tree(name) + "\n" + text[end:]
    for width, expected in [(6, 1), (4, 11), (2, 1)]:
        indent = " " * width
        pattern = rf"^{indent}else if \$currentPage == 19\n.*?(?=^{indent}endif\b)"
        text, count = re.subn(pattern, more_pages, text, flags=re.M | re.S)
        if count != expected:
            raise ValueError(f"Unexpected page table in {name}")
    start = text.index("[Resource2DLeftMenuPage19]")
    end = text.index("[Resource2DCursor]", start)
    template = text[start:end].rstrip() + "\n\n"
    labels = "".join(template.replace("19", str(p)) for p in range(20, 40))
    return (text[:end] + labels + text[end:]).replace("\n", "\r\n").encode("ascii")


def add_shortcut(menu):
    jump = """

; CC960 - move 20 pages within the currently visible category.
[KeyCC960Jump]
Key = Control J
condition = $current_menu != 0
type = activate
run = CommandListCC960Jump

[CommandListCC960Jump]
"""
    for index, body in enumerate(BODIES):
        key = "$" + body.lower()
        path = PREFIX + body + ".ini\\"
        current = "$" + path + "currentPage"
        jump += "else " if index else ""
        jump += f"if $current_menu == {key}_slot1 || $current_menu == {key}_slot2\n"
        jump += f"  {current} = ( {current} + 20 ) % $" + path + "maxPages\n"
        jump += f"  run = CommandList{path}UpdateListing\n"
    return menu + (jump + "endif\n").replace("\n", "\r\n").encode("ascii")


def build(folder):
    if folder == ROOT or folder in ROOT.parents:
        raise ValueError("Move the builder outside the framework folder first.")
    if OUTPUT.exists():
        raise ValueError("Move the existing CC960-output folder elsewhere first.")
    for slot in range(481, 961):
        if (folder / str(slot)).exists():
            raise ValueError(f"Slot {slot} already exists. Check for installed packs or a previous build.")
    original = checked_files("input", folder)
    labels = checked_files("label", ROOT / "labels")
    generated = {}
    for body in BODIES:
        name = body + ".ini"
        generated[name] = expand(name, original[name])
    generated["Menu.ini"] = add_shortcut(original["Menu.ini"])
    generated["update.bat"] = original["update.bat"].replace(b"1,1,480", b"1,1,960")

    OUTPUT.mkdir()
    install = OUTPUT / "INSTALL"
    install.mkdir()
    with ZipFile(OUTPUT / "RESTORE-480.zip", "x", compression=ZIP_DEFLATED) as archive:
        for name, contents in generated.items():
            archive.writestr(name, original[name])
            (install / name).write_bytes(contents)
    checked_files("output", install)
    (install / "shared").mkdir()
    for name, contents in labels.items():
        (install / "shared" / name).write_bytes(contents)
    for slot in range(481, 961):
        target = install / str(slot)
        target.mkdir()
        for body in BODIES:
            name = body + ".ini"
            (target / name).write_bytes(original["DISABLED template/" + name])
    print(f"Build complete. Your installation is unchanged.\nOutput: {OUTPUT}")
    print("Follow the local build steps in docs/GUIDE.md. Keep RESTORE-480.zip outside Mods.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="CostumeCustomizer folder containing Menu.ini")
    args = parser.parse_args()
    try:
        build(args.folder.resolve())
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f"Build stopped. Do not install partial output.\n{exc}\n")
