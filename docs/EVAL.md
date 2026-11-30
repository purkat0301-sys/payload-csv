# How payload-csv was checked

The weight arithmetic is ordinary addition, recomputed with `Decimal`.

- Planning payloads in the table are 20GP 28,200, 40GP 26,700, 40HC 26,500 and 45HC 25,600 kilograms. These are industry-typical planning figures, assuming a common 30,480 kg maximum gross mass minus a typical tare. They are not a measurement of any one box, and they vary by carrier and equipment interchange receipt.
- `examples/load-clean.csv` loads 20,000 kg into a 40HC (below 95% of 26,500). CI requires a clean report.
- `examples/load.csv` overfills a 20GP (30,000 kg vs 28,200), sits tight in a 40GP (26,000 kg vs 26,700), and names an unknown type. The unit tests require those three codes, and CI diffs the full output.

This is not a VGM certificate and not a test against a live booking.
