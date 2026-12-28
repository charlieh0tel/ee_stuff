# HP part-number check digit

HP parts lists print a one-digit check digit (CD) after each part number.
`hp_cd.py` computes it.

## Formula

Starting at the rightmost character, weight the digits 1, 2, 1, 2, ...  The
dash takes a weight slot but contributes nothing.  Sum the weighted digits
(weighted digits are not split as in Luhn), add a constant that depends on
the format, and take the result mod 10:

| Format | Example       | Weights, left to right    | Constant |
|--------|---------------|---------------------------|----------|
| 4x4    | `NNNN-NNNN`   | 1,2,1,2, - ,2,1,2,1       | +2       |
| 5x5    | `NNNNN-NNNNN` | 1,2,1,2,1, - ,1,2,1,2,1   | +6       |

## Evidence

`hp_cd_data.txt` holds 141 part/CD pairs taken from the parts lists in the
HP 11848A service manual: 108 4x4 and 33 5x5.

    $ ./hp_cd.py --check hp_cd_data.txt
    137/141 match

All 33 5x5 entries match.  The 11848-610xx cable run shows the formula at
work: 11848-61009 gives 0 and 11848-61010 gives 3.

An exhaustive search over all linear weightings, done mod 2 and mod 5
separately, finds this weighting as the unique best fit.  Luhn-style digit
summing fits worse.

### Misses

| Part      | Manual | Formula | Likely cause                         |
|-----------|--------|---------|--------------------------------------|
| 1820-1201 | 8      | 6       | OCR (6 read as 8)                    |
| 0160-5469 | 6      | 5       | OCR (5 read as 6)                    |
| 1901-1098 | 3      | 1       | misread part number or HP typo       |
| 0340-1195 | 2      | 8       | misread part number or HP typo       |

The last two read the same everywhere they appear in the scan, so OCR is
unlikely; either the part number was misread or the manual has a typo.

## Usage

    ./hp_cd.py 0160-3324 11848-61009    # print the CD of each part
    ./hp_cd.py --check hp_cd_data.txt   # check the formula against the data

`--check` exits 0 even when there are misses.
