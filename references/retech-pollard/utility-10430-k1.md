# AES utility drawing 10430-K1, revision C

Two JPEGs cover the same sheet dated 2004-01-29. Both show the utility drawing
title block and the colored marks in the central plan. The title block in view B
provides the clearer drawing number. The low elevation dated 2004-01-30 has its
own archive entry and an unresolved drawing-number suffix.

## Open a source view

| View | Original JPEG | Native title-block rectangle |
| --- | --- | --- |
| A | [1000001994.jpg](originals/1000001994.jpg) | (187, 943)–(366, 1433) |
| B | [1000002005.jpg](originals/1000002005.jpg) | (975, 900)–(1364, 1125) |

[View registry](utility-views.tsv) records the file sizes in pixels, SHA-256
digests, title-block rectangles and reading rotations. Coordinates start at
zero in the upper-left corner of the decoded JPEG. Rectangles include their
upper-left point and exclude their lower-right point. View A is sideways as
stored. Turning it 90° counterclockwise for reading maps its native
`(x,y)` to `(y,1151−x)`. View B is upright as stored.

[Shared landmarks](utility-landmarks.tsv) gives native pixel locations in both
images. These manually selected points identify printed frame intersections,
a letter and red marks on the paper. They provide a direct way to find the
same detail in the other photograph. The coordinates describe image pixels.

## Registration status

The fold changes the local appearance of the paper across the central plan.
In a trial with one projective transform from A to B, the four rows marked
`fit` set the transform, and the four red-mark rows were withheld. Euclidean
miss distances in B, in table order, were **49.8, 66.3, 104.7 and 85.2 pixels**.
Manual landmark picks were within a few pixels of the mark centers. The red
marks span roughly 10 pixels in B. All four misses exceed the feature itself.
Both originals therefore remain the usable output for this sheet. The central
folds, seam placement, local warps and confidence in geometry away from the
indexed marks remain unresolved.

The experimental [paper-photo renderer](https://github.com/the-twin-pines/declutter-semireflective-screen-camera-schematic/blob/baafa7e031bf009a0a4d85e632082ed72132bddd/experiments/paper-stitch/README.md)
accepts a supplied transform, coverage rectangles and optional mesh. These
indexed marks alone leave that geometry open. The trial concerns one paired
paper drawing. The other archive sheets retain their own identities.

Run `python3 references/retech-pollard/check-utility-views.py` from the
repository root to check identities, hashes and bounds. The check also
exercises a changed photograph, a swapped pair and an unrelated drawing.
