# WeWins SIMLOCK — network unlock code calculator

**Русская версия: [Читать инструкцию на русском](README.md).**

An offline Python calculator for the eight-digit NCK code used by the examined **Azercell / WeWins MF25** firmware. It calculates the code from the IMEI without connecting to the router or sending the IMEI to a server.

**Verified by the owner on one device:** the router accepted the calculated code and worked with another carrier's SIM after unlocking. This does not establish compatibility with every MF25 or other carriers' firmware.

## Compatibility and earlier implementations

Updated December 10, 2026. This algorithm is not exclusive to the MF25. Compatibility is tracked by **model + carrier + firmware**, not by chipset name.

| Device | Firmware / WebUI / HW | Evidence | Status |
| --- | --- | --- | --- |
| WeWins MF25 / Azercell | B06 / W06 / M01 (`Mobile.Router.*`) | `libwewins.so` analysis; owner confirmed code acceptance and operation with another SIM | Tested by this project on one unit |
| Megafon MM200-1 USB Wi-Fi | B02 / W01 / M01 (`Mobile.Router.*`) | [Owner report #131](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=143753771), earlier calculator using the same formula | External report of code acceptance; report author did not test internet access |
| Megafon M150-4, MR150-6, MR150-7, MR150-11, SW08 | Unknown | [Mention of another calculator covering these models](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=143025777) | Research candidates; compatibility with our formula is unconfirmed |
| Other carriers, firmware and WeWins devices; ZTE MF25 | Unknown | Insufficient evidence | Untested |

**A shared SIMLOCK algorithm does not imply interchangeable firmware, dumps or loaders.** Do not transfer flashing instructions between models.

### Existing project

[SachaTending/megafon_m200-1_expreriments](https://github.com/SachaTending/megafon_m200-1_expreriments) already provides a Python calculator for the MM200-1. The [reviewed `keygen.py` revision](https://github.com/SachaTending/megafon_m200-1_expreriments/blob/765a2802da16a29820d4a87277531fa4f59f4ed3/keygen.py) was published on March 1, 2025; the project is licensed under GPL-3.0. Its author sasasabaev679 [introduced it in 4PDA post #71](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=135586114). Success reports include [#72](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=135625263) and [#76](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=136277610).

Our implementation was independently written from MF25 firmware analysis; the earlier implementation was discovered afterwards. We do not claim to have discovered the formula first. No GPL source has been incorporated into this MIT repository. Its functions were checked separately locally: outputs matched on 10,003 synthetic inputs, and its division routine matched `divmod(total, 10)` for every possible sum, 0…72. This establishes computational equivalence, not additional hardware testing.

[USER@555's post #129](https://4pda.to/forum/index.php?showtopic=1054214&view=findpost&p=143026839), dated April 20, 2026, attaches `keygen.zip` and says it includes C source. The C code supplied by this project's owner uses the same table and windows; its manual division computes `% 10`. The archive was not independently inspected and its executables were not run. The nearby model list refers to a different calculator and cannot automatically be applied to ours.

### Expanding device coverage

1. Record the exact model, manufacturer, carrier, firmware, WebUI and hardware versions. A shared `Mobile.Router.*` label, Qualcomm MDM9207 chipset or `libwewins.so` filename is only a research lead.
2. If firmware is lawfully available, inspect both code generation and the actual NCK verification path: IMEI input, substitution table, eight windows, modulo 10 and any extra parameters. A matching table alone is insufficient.
3. Compare against an already known working code, or report acceptance on your own device. Record network registration and internet access separately. Do not repeat a rejected code.
4. Open an Issue using the compatibility template. Do not publicly include full IMEIs, NCKs, serial numbers, passwords or firmware dumps. Use synthetic inputs for algorithm examples.

The maximum supported model count is currently unknown: different firmware can change the formula. Evidence currently consists of our MF25 test and external MM200-1 reports; the other listed models remain candidates.

## Verified configuration

| Parameter | Value |
| --- | --- |
| Manufacturer | Shenzhen WeWins Wireless Co., Ltd |
| Model on the label | MF25 |
| Carrier | Azercell, Azerbaijan |
| WebUI | `Mobile.Router.W06` |
| Firmware | `Mobile.Router.B06` |
| Hardware version | `Mobile.Router.M01` |
| Manufacturing date of the examined unit | 07/2023 |
| Chipset | Qualcomm MDM9207 |

![WeWins MF25: model and manufacturer on the label beneath the battery](docs/images/router-label.png)

Do not confuse this device with the ZTE MF25. The Copyright 2020 notice in the interface does not identify the hardware revision or NAND type. Compatibility with the Megafon MR150-7, MTS devices, and other variants has not been verified.

## Usage

Python 3 is required. There are no third-party dependencies. Download `mf25_unlock.py` from this repository.

1. Find your router's IMEI on its label or in its interface. You need all 15 digits.
2. Run the calculator and enter the IMEI when prompted:

   ```bash
   python3 mf25_unlock.py
   ```

   On Windows, you can use `py -3 mf25_unlock.py`. The script's prompts and error messages are currently in Russian; `IMEI (15 цифр)` means `IMEI (15 digits)`.

3. Turn off the router, insert another carrier's SIM, and turn it on normally.
4. Connect to its Wi-Fi and open `http://192.168.1.1` or the address printed on your label. Sign in using your current administrator credentials.
5. Enter the calculated eight digits in the network unlock form. This is the **SIMLOCK/NCK** code, not the SIM card's PIN or PUK.
6. Check network registration and internet access. If the router registers on the network but has no internet access, check the new carrier's APN settings.

If the code is rejected, do not keep entering it: check the IMEI, model, and firmware version. Unlock attempts are limited. Do not use a code from someone else's example.

You can also pass the IMEI as an argument (it will remain in your terminal's command history):

```bash
python3 mf25_unlock.py 123456789012345
# 95097454 — synthetic example only, not a code for your device
```

**Using the calculator does not require EDL/9008, shorting contacts, dumping flash memory, flashing firmware, or changing the IMEI.** Those operations were part of the research, not the normal code-based unlocking procedure.

## Unlock screen

The Azercell interface on the examined device before unlocking. The IMEI is partially obscured in the screenshot.

![WeWins MF25 Azercell SIMLOCK screen](docs/images/simlock-screen.png)

## Algorithm

The exported functions `get_network_unlock_code` and `ven_check_network_unlock` were found in the extracted `/app/lib/libwewins.so` library.

The substitution table for digits `0…9` is:

```text
6, 4, 1, 5, 3, 8, 2, 9, 7, 0
```

Each IMEI digit is replaced with its table value. The algorithm then sums eight overlapping windows of eight values: positions 0–7, 1–8, …, 7–14. The last decimal digit of each sum forms one digit of the code. The machine code limits each sum to one byte; the calculator preserves that operation, although the sum cannot exceed 72 here.

The verification function compares the entered code with the calculated value. The Python implementation was written from static analysis of the ARM function. The device owner tested the code on the actual router. ARM emulation was not completed and is not presented as validation.

The calculator adds input validation for length and ASCII digits. It does not validate the IMEI's Luhn check digit, so enter the IMEI carefully. The calculator does not modify the device or consume unlock attempts; an attempt is made only when you submit a code through the router's interface.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Tests use synthetic values. Personal IMEIs and serial numbers are not included in the text or tests; the owner has partially obscured them in the illustrations. The label photo is published as supplied and approved by the owner, including the factory Wi-Fi credentials. Firmware dumps and the manufacturer's library are not included in this repository.

## Research references

- [Megafon MR150-7 discussion on 4PDA](https://4pda.to/forum/index.php?showtopic=1063252) — the starting point for the research; instructions for other hardware revisions are not instructions for the MF25.
- [forth32/qtools](https://github.com/forth32/qtools) — NAND reading tools.
- [bkerler/edl](https://github.com/bkerler/edl) and [bkerler/Loaders](https://github.com/bkerler/Loaders) — Qualcomm Sahara and loader research.
- [ubi_reader](https://github.com/onekey-sec/ubi_reader) — filesystem extraction.

The calculator source code and documentation are distributed under the MIT license. Third-party firmware and tools have their own licenses.
