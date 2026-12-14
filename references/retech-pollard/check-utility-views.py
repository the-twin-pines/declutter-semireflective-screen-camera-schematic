"""Validate source identity and coordinate bounds for the paired utility photographs."""

import csv
from hashlib import sha256
from pathlib import Path


ARCHIVE = Path(__file__).resolve().parent
SHEET = ("AES", "10430-K1", "C", "2004-01-29")
PHOTOS = {
    "A": ("originals/1000001994.jpg", 90),
    "B": ("originals/1000002005.jpg", 0),
}


def rows(name):
    with (ARCHIVE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def reject_if(condition, reason):
    if condition:
        raise ValueError(reason)


def validate(views, manifest, marks, read_bytes):
    reject_if([view["view_id"] for view in views] != list(PHOTOS), "expected views A and B")
    sizes = {}
    digests = set()
    for view in views:
        key = view["view_id"]
        filename = view["file"]
        source = manifest[filename]
        sheet = tuple(source[k] for k in ("document_family", "document_id", "revision", "document_date"))
        reject_if(sheet != SHEET, f"{key} refers to another drawing")
        canonical, rotation = PHOTOS[key]
        reject_if(filename != canonical, f"{key} uses the other camera view")
        reject_if(int(view["reading_rotation_ccw_deg"]) != rotation, f"{key} reading rotation")
        width, height = int(view["width_px"]), int(view["height_px"])
        reject_if((width, height) != (int(source["width_px"]), int(source["height_px"])), f"{key} image dimensions")
        content = read_bytes(filename)
        digest = sha256(content).hexdigest()
        reject_if(len(content) != int(source["bytes"]) or digest != view["sha256"] or digest != source["sha256"], f"{key} source bytes changed")
        reject_if(digest in digests, f"{key} duplicates another view")
        digests.add(digest)
        sizes[key] = width, height
        x0, y0, x1, y1 = (int(view[f"title_{axis}"]) for axis in ("x0", "y0", "x1", "y1"))
        reject_if(not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height), f"{key} title region out of bounds")

    identifiers = set()
    roles = {"fit": 0, "holdout": 0}
    for mark in marks:
        identifier = mark["mark_id"]
        reject_if(not identifier or identifier in identifiers or not mark["visible_mark"], "invalid landmark identity")
        identifiers.add(identifier)
        roles[mark["projective_trial"]] += 1
        for key, (width, height) in sizes.items():
            axis = key.lower()
            x, y = int(mark[f"{axis}_x"]), int(mark[f"{axis}_y"])
            reject_if(not (0 <= x < width and 0 <= y < height), f"{identifier} outside view {key}")
    reject_if(roles != {"fit": 4, "holdout": 4}, "unexpected trial partition")


def check_rejected(expected, views, manifest, marks, read_bytes):
    try:
        validate(views, manifest, marks, read_bytes)
    except ValueError as error:
        if str(error) != expected:
            raise
        print(f"Rejected {error}")
        return
    raise ValueError(f"expected rejection: {expected}")


def main():
    views = rows("utility-views.tsv")
    marks = rows("utility-landmarks.tsv")
    sources = {row["file"]: row for row in rows("source-manifest.tsv")}

    def read_bytes(filename):
        return (ARCHIVE / filename).read_bytes()

    validate(views, sources, marks, read_bytes)
    print(f"Verified {len(views)} source views and {len(marks)} native-pixel landmark pairs")

    def changed_bytes(filename):
        content = read_bytes(filename)
        if filename == PHOTOS["A"][0]:
            return content[:-1] + bytes([content[-1] ^ 1])
        return content

    check_rejected("A source bytes changed", views, sources, marks, changed_bytes)
    swapped = [dict(views[1], view_id="A"), dict(views[0], view_id="B")]
    check_rejected("A uses the other camera view", swapped, sources, marks, read_bytes)
    unrelated = sources["originals/1000002001.jpg"]
    wrong_sheet = [dict(views[0], **{key: unrelated[key] for key in ("file", "sha256", "width_px", "height_px")}), views[1]]
    check_rejected("A refers to another drawing", wrong_sheet, sources, marks, read_bytes)


if __name__ == "__main__":
    main()
